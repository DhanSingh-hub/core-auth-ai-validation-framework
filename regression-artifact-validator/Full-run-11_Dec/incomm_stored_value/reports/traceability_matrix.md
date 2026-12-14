# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-2410bba655` · Filter `full-atl105` · Selection `{"network": ["INCOMM"], "platform": ["BUYPASS"], "program": ["STORED_VALUE"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T12:32:16.395566+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T12:32:17.745140+00:00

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
| Total scenarios / test cases | 232 / 237 |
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
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006758 |  | PASS | test_data/TD-TC-006758.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006759 |  | PASS | step 1: test_data/TD-TC-006759.step1.account-verification.json; step 2: test_data/TD-TC-006759.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006760 |  | PASS | test_data/TD-TC-006760.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-006764 |  | PASS | test_data/TD-TC-006764.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-006765 |  | PASS | step 1: test_data/TD-TC-006765.step1.account-verification.json; step 2: test_data/TD-TC-006765.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-006766 |  | PASS | test_data/TD-TC-006766.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-006755 |  | PASS | test_data/TD-TC-006755.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-006756 |  | PASS | step 1: test_data/TD-TC-006756.step1.account-verification.json; step 2: test_data/TD-TC-006756.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-006757 |  | PASS | test_data/TD-TC-006757.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-006761 |  | PASS | test_data/TD-TC-006761.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-006762 |  | PASS | step 1: test_data/TD-TC-006762.step1.account-verification.json; step 2: test_data/TD-TC-006762.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-006763 |  | PASS | test_data/TD-TC-006763.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006635 |  | PASS | test_data/TD-TC-006635.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006637 |  | PASS | test_data/TD-TC-006637.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006638 |  | PASS | test_data/TD-TC-006638.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006639 |  | PASS | test_data/TD-TC-006639.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006641 |  | PASS | test_data/TD-TC-006641.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006642 |  | PASS | test_data/TD-TC-006642.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006646 |  | PASS | test_data/TD-TC-006646.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006647 |  | PASS | test_data/TD-TC-006647.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006648 |  | PASS | test_data/TD-TC-006648.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006649 |  | PASS | step 1: test_data/TD-TC-006649.step1.auth-only.json; step 2: test_data/TD-TC-006649.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006650 |  | PASS | step 1: test_data/TD-TC-006650.step1.auth-only.json; step 2: test_data/TD-TC-006650.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006651 |  | PASS | step 1: test_data/TD-TC-006651.step1.auth-only.json; step 2: test_data/TD-TC-006651.step2.completion.json; step 3: test_data/TD-TC-006651.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006652 |  | PASS | step 1: test_data/TD-TC-006652.step1.auth-only.json; step 2: test_data/TD-TC-006652.step2.completion.json; step 3: test_data/TD-TC-006652.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006653 |  | PASS | step 1: test_data/TD-TC-006653.step1.auth-only.json; step 2: test_data/TD-TC-006653.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006654 |  | PASS | step 1: test_data/TD-TC-006654.step1.auth-only.json; step 2: test_data/TD-TC-006654.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006655 |  | PASS | step 1: test_data/TD-TC-006655.step1.auth-only.json; step 2: test_data/TD-TC-006655.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006656 |  | PASS | step 1: test_data/TD-TC-006656.step1.auth-only.json; step 2: test_data/TD-TC-006656.step2.cancellation.json; step 3: test_data/TD-TC-006656.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006657 |  | PASS | step 1: test_data/TD-TC-006657.step1.auth-only.json; step 2: test_data/TD-TC-006657.step2.cancellation.json; step 3: test_data/TD-TC-006657.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006658 |  | PASS | step 1: test_data/TD-TC-006658.step1.auth-only.json; step 2: test_data/TD-TC-006658.step2.completion.json; step 3: test_data/TD-TC-006658.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006659 |  | PASS | step 1: test_data/TD-TC-006659.step1.auth-only.json; step 2: test_data/TD-TC-006659.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006661 |  | PASS | step 1: test_data/TD-TC-006661.step1.auth-only.json; step 2: test_data/TD-TC-006661.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006662 |  | PASS | test_data/TD-TC-006662.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006663 |  | PASS | test_data/TD-TC-006663.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006665 |  | PASS | test_data/TD-TC-006665.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006698 |  | PASS | test_data/TD-TC-006698.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006700 |  | PASS | test_data/TD-TC-006700.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006701 |  | PASS | test_data/TD-TC-006701.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006702 |  | PASS | test_data/TD-TC-006702.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006704 |  | PASS | test_data/TD-TC-006704.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006705 |  | PASS | test_data/TD-TC-006705.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006709 |  | PASS | test_data/TD-TC-006709.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006710 |  | PASS | test_data/TD-TC-006710.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006711 |  | PASS | test_data/TD-TC-006711.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006712 |  | PASS | test_data/TD-TC-006712.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006713 |  | PASS | step 1: test_data/TD-TC-006713.step1.auth-only.json; step 2: test_data/TD-TC-006713.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006714 |  | PASS | step 1: test_data/TD-TC-006714.step1.auth-only.json; step 2: test_data/TD-TC-006714.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006715 |  | PASS | step 1: test_data/TD-TC-006715.step1.auth-only.json; step 2: test_data/TD-TC-006715.step2.completion.json; step 3: test_data/TD-TC-006715.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006716 |  | PASS | step 1: test_data/TD-TC-006716.step1.auth-only.json; step 2: test_data/TD-TC-006716.step2.completion.json; step 3: test_data/TD-TC-006716.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006717 |  | PASS | step 1: test_data/TD-TC-006717.step1.auth-only.json; step 2: test_data/TD-TC-006717.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006718 |  | PASS | step 1: test_data/TD-TC-006718.step1.auth-only.json; step 2: test_data/TD-TC-006718.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006719 |  | PASS | step 1: test_data/TD-TC-006719.step1.auth-only.json; step 2: test_data/TD-TC-006719.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006720 |  | PASS | step 1: test_data/TD-TC-006720.step1.auth-only.json; step 2: test_data/TD-TC-006720.step2.cancellation.json; step 3: test_data/TD-TC-006720.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006721 |  | PASS | step 1: test_data/TD-TC-006721.step1.auth-only.json; step 2: test_data/TD-TC-006721.step2.cancellation.json; step 3: test_data/TD-TC-006721.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006722 |  | PASS | step 1: test_data/TD-TC-006722.step1.auth-only.json; step 2: test_data/TD-TC-006722.step2.completion.json; step 3: test_data/TD-TC-006722.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006723 |  | PASS | step 1: test_data/TD-TC-006723.step1.auth-only.json; step 2: test_data/TD-TC-006723.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006725 |  | PASS | step 1: test_data/TD-TC-006725.step1.auth-only.json; step 2: test_data/TD-TC-006725.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006726 |  | PASS | test_data/TD-TC-006726.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006727 |  | PASS | test_data/TD-TC-006727.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006729 |  | PASS | test_data/TD-TC-006729.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006599 |  | PASS | test_data/TD-TC-006599.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006601 |  | PASS | test_data/TD-TC-006601.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006602 |  | PASS | test_data/TD-TC-006602.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006603 |  | PASS | test_data/TD-TC-006603.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006605 |  | PASS | test_data/TD-TC-006605.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006606 |  | PASS | test_data/TD-TC-006606.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006610 |  | PASS | test_data/TD-TC-006610.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006611 |  | PASS | test_data/TD-TC-006611.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006612 |  | PASS | test_data/TD-TC-006612.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006613 |  | PASS | test_data/TD-TC-006613.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006614 |  | PASS | test_data/TD-TC-006614.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006615 |  | PASS | test_data/TD-TC-006615.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006616 |  | PASS | step 1: test_data/TD-TC-006616.step1.auth-only.json; step 2: test_data/TD-TC-006616.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006617 |  | PASS | step 1: test_data/TD-TC-006617.step1.auth-only.json; step 2: test_data/TD-TC-006617.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006618 |  | PASS | step 1: test_data/TD-TC-006618.step1.auth-only.json; step 2: test_data/TD-TC-006618.step2.completion.json; step 3: test_data/TD-TC-006618.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006619 |  | PASS | step 1: test_data/TD-TC-006619.step1.auth-only.json; step 2: test_data/TD-TC-006619.step2.completion.json; step 3: test_data/TD-TC-006619.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006620 |  | PASS | step 1: test_data/TD-TC-006620.step1.auth-only.json; step 2: test_data/TD-TC-006620.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006621 |  | PASS | step 1: test_data/TD-TC-006621.step1.auth-only.json; step 2: test_data/TD-TC-006621.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006622 |  | PASS | step 1: test_data/TD-TC-006622.step1.auth-only.json; step 2: test_data/TD-TC-006622.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006623 |  | PASS | step 1: test_data/TD-TC-006623.step1.auth-only.json; step 2: test_data/TD-TC-006623.step2.cancellation.json; step 3: test_data/TD-TC-006623.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006624 |  | PASS | step 1: test_data/TD-TC-006624.step1.auth-only.json; step 2: test_data/TD-TC-006624.step2.cancellation.json; step 3: test_data/TD-TC-006624.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006625 |  | PASS | step 1: test_data/TD-TC-006625.step1.auth-only.json; step 2: test_data/TD-TC-006625.step2.completion.json; step 3: test_data/TD-TC-006625.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006626 |  | PASS | step 1: test_data/TD-TC-006626.step1.auth-only.json; step 2: test_data/TD-TC-006626.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006628 |  | PASS | step 1: test_data/TD-TC-006628.step1.auth-only.json; step 2: test_data/TD-TC-006628.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006630 |  | PASS | test_data/TD-TC-006630.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006632 |  | PASS | test_data/TD-TC-006632.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006633 |  | PASS | test_data/TD-TC-006633.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006634 |  | PASS | test_data/TD-TC-006634.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL | business_scenario | request | TC-006666 |  | PASS | test_data/TD-TC-006666.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL | business_scenario | request | TC-006668 |  | PASS | test_data/TD-TC-006668.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL | business_scenario | request | TC-006669 |  | PASS | test_data/TD-TC-006669.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL | business_scenario | request | TC-006670 |  | PASS | test_data/TD-TC-006670.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL | business_scenario | request | TC-006672 |  | PASS | test_data/TD-TC-006672.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL | business_scenario | request | TC-006673 |  | PASS | test_data/TD-TC-006673.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL | business_scenario | request | TC-006677 |  | PASS | test_data/TD-TC-006677.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL | business_scenario | request | TC-006678 |  | PASS | test_data/TD-TC-006678.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL | business_scenario | request | TC-006679 |  | PASS | test_data/TD-TC-006679.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL | business_scenario | request | TC-006680 |  | PASS | test_data/TD-TC-006680.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL | business_scenario | request | TC-006681 |  | PASS | step 1: test_data/TD-TC-006681.step1.auth-only.json; step 2: test_data/TD-TC-006681.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL | business_scenario | request | TC-006682 |  | PASS | step 1: test_data/TD-TC-006682.step1.auth-only.json; step 2: test_data/TD-TC-006682.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL | business_scenario | request | TC-006683 |  | PASS | step 1: test_data/TD-TC-006683.step1.auth-only.json; step 2: test_data/TD-TC-006683.step2.completion.json; step 3: test_data/TD-TC-006683.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL | business_scenario | request | TC-006684 |  | PASS | step 1: test_data/TD-TC-006684.step1.auth-only.json; step 2: test_data/TD-TC-006684.step2.completion.json; step 3: test_data/TD-TC-006684.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL | business_scenario | request | TC-006685 |  | PASS | step 1: test_data/TD-TC-006685.step1.auth-only.json; step 2: test_data/TD-TC-006685.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL | business_scenario | request | TC-006686 |  | PASS | step 1: test_data/TD-TC-006686.step1.auth-only.json; step 2: test_data/TD-TC-006686.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL | business_scenario | request | TC-006687 |  | PASS | step 1: test_data/TD-TC-006687.step1.auth-only.json; step 2: test_data/TD-TC-006687.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL | business_scenario | request | TC-006688 |  | PASS | step 1: test_data/TD-TC-006688.step1.auth-only.json; step 2: test_data/TD-TC-006688.step2.cancellation.json; step 3: test_data/TD-TC-006688.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL | business_scenario | request | TC-006689 |  | PASS | step 1: test_data/TD-TC-006689.step1.auth-only.json; step 2: test_data/TD-TC-006689.step2.cancellation.json; step 3: test_data/TD-TC-006689.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL | business_scenario | request | TC-006690 |  | PASS | step 1: test_data/TD-TC-006690.step1.auth-only.json; step 2: test_data/TD-TC-006690.step2.completion.json; step 3: test_data/TD-TC-006690.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL | business_scenario | request | TC-006691 |  | PASS | step 1: test_data/TD-TC-006691.step1.auth-only.json; step 2: test_data/TD-TC-006691.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL | business_scenario | request | TC-006693 |  | PASS | step 1: test_data/TD-TC-006693.step1.auth-only.json; step 2: test_data/TD-TC-006693.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL | business_scenario | request | TC-006694 |  | PASS | test_data/TD-TC-006694.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL | business_scenario | request | TC-006695 |  | PASS | test_data/TD-TC-006695.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL | business_scenario | request | TC-006697 |  | PASS | test_data/TD-TC-006697.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006746 |  | PASS | test_data/TD-TC-006746.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006747 |  | PASS | step 1: test_data/TD-TC-006747.step1.balance-inquiry.json; step 2: test_data/TD-TC-006747.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006748 |  | PASS | test_data/TD-TC-006748.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-006752 |  | PASS | test_data/TD-TC-006752.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-006753 |  | PASS | step 1: test_data/TD-TC-006753.step1.balance-inquiry.json; step 2: test_data/TD-TC-006753.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-006754 |  | PASS | test_data/TD-TC-006754.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-006827 |  | PASS | test_data/TD-TC-006827.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-006743 |  | PASS | test_data/TD-TC-006743.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-006744 |  | PASS | step 1: test_data/TD-TC-006744.step1.balance-inquiry.json; step 2: test_data/TD-TC-006744.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-006749 |  | PASS | test_data/TD-TC-006749.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-006750 |  | PASS | step 1: test_data/TD-TC-006750.step1.balance-inquiry.json; step 2: test_data/TD-TC-006750.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-006751 |  | PASS | test_data/TD-TC-006751.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006565 |  | PASS | test_data/TD-TC-006565.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006566 |  | PASS | test_data/TD-TC-006566.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006567 |  | PASS | step 1: test_data/TD-TC-006567.step1.purchase.json; step 2: test_data/TD-TC-006567.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006568 |  | PASS | step 1: test_data/TD-TC-006568.step1.purchase.json; step 2: test_data/TD-TC-006568.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006569 |  | PASS | step 1: test_data/TD-TC-006569.step1.purchase.json; step 2: test_data/TD-TC-006569.step2.timeout-reversal.json; step 3: test_data/TD-TC-006569.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006570 |  | PASS | step 1: test_data/TD-TC-006570.step1.purchase.json; step 2: test_data/TD-TC-006570.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006571 |  | PASS | step 1: test_data/TD-TC-006571.step1.purchase.json; step 2: test_data/TD-TC-006571.step2.timeout-reversal.json; step 3: test_data/TD-TC-006571.step3.timeout-reversal.json; step 4: test_data/TD-TC-006571.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006572 |  | PASS | step 1: test_data/TD-TC-006572.step1.purchase.json; step 2: test_data/TD-TC-006572.step2.reversal.json; step 3: test_data/TD-TC-006572.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006573 |  | PASS | step 1: test_data/TD-TC-006573.step1.purchase.json; step 2: test_data/TD-TC-006573.step2.timeout-reversal.json; step 3: test_data/TD-TC-006573.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006574 |  | PASS | step 1: test_data/TD-TC-006574.step1.purchase.json; step 2: test_data/TD-TC-006574.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006576 |  | PASS | test_data/TD-TC-006576.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006588 |  | PASS | test_data/TD-TC-006588.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006589 |  | PASS | test_data/TD-TC-006589.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006590 |  | PASS | step 1: test_data/TD-TC-006590.step1.purchase.json; step 2: test_data/TD-TC-006590.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006591 |  | PASS | step 1: test_data/TD-TC-006591.step1.purchase.json; step 2: test_data/TD-TC-006591.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006592 |  | PASS | step 1: test_data/TD-TC-006592.step1.purchase.json; step 2: test_data/TD-TC-006592.step2.timeout-reversal.json; step 3: test_data/TD-TC-006592.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006593 |  | PASS | step 1: test_data/TD-TC-006593.step1.purchase.json; step 2: test_data/TD-TC-006593.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006594 |  | PASS | step 1: test_data/TD-TC-006594.step1.purchase.json; step 2: test_data/TD-TC-006594.step2.timeout-reversal.json; step 3: test_data/TD-TC-006594.step3.timeout-reversal.json; step 4: test_data/TD-TC-006594.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006595 |  | PASS | step 1: test_data/TD-TC-006595.step1.purchase.json; step 2: test_data/TD-TC-006595.step2.reversal.json; step 3: test_data/TD-TC-006595.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006596 |  | PASS | step 1: test_data/TD-TC-006596.step1.purchase.json; step 2: test_data/TD-TC-006596.step2.timeout-reversal.json; step 3: test_data/TD-TC-006596.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006597 |  | PASS | step 1: test_data/TD-TC-006597.step1.purchase.json; step 2: test_data/TD-TC-006597.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006598 |  | PASS | test_data/TD-TC-006598.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006554 |  | PASS | test_data/TD-TC-006554.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006555 |  | PASS | test_data/TD-TC-006555.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006556 |  | PASS | step 1: test_data/TD-TC-006556.step1.purchase.json; step 2: test_data/TD-TC-006556.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006557 |  | PASS | step 1: test_data/TD-TC-006557.step1.purchase.json; step 2: test_data/TD-TC-006557.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006558 |  | PASS | step 1: test_data/TD-TC-006558.step1.purchase.json; step 2: test_data/TD-TC-006558.step2.timeout-reversal.json; step 3: test_data/TD-TC-006558.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006559 |  | PASS | step 1: test_data/TD-TC-006559.step1.purchase.json; step 2: test_data/TD-TC-006559.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006560 |  | PASS | step 1: test_data/TD-TC-006560.step1.purchase.json; step 2: test_data/TD-TC-006560.step2.timeout-reversal.json; step 3: test_data/TD-TC-006560.step3.timeout-reversal.json; step 4: test_data/TD-TC-006560.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006561 |  | PASS | step 1: test_data/TD-TC-006561.step1.purchase.json; step 2: test_data/TD-TC-006561.step2.reversal.json; step 3: test_data/TD-TC-006561.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006562 |  | PASS | step 1: test_data/TD-TC-006562.step1.purchase.json; step 2: test_data/TD-TC-006562.step2.timeout-reversal.json; step 3: test_data/TD-TC-006562.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006563 |  | PASS | step 1: test_data/TD-TC-006563.step1.purchase.json; step 2: test_data/TD-TC-006563.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL | business_scenario | request | TC-006577 |  | PASS | test_data/TD-TC-006577.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL | business_scenario | request | TC-006578 |  | PASS | test_data/TD-TC-006578.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL | business_scenario | request | TC-006579 |  | PASS | step 1: test_data/TD-TC-006579.step1.purchase.json; step 2: test_data/TD-TC-006579.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL | business_scenario | request | TC-006580 |  | PASS | step 1: test_data/TD-TC-006580.step1.purchase.json; step 2: test_data/TD-TC-006580.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL | business_scenario | request | TC-006581 |  | PASS | step 1: test_data/TD-TC-006581.step1.purchase.json; step 2: test_data/TD-TC-006581.step2.timeout-reversal.json; step 3: test_data/TD-TC-006581.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL | business_scenario | request | TC-006582 |  | PASS | step 1: test_data/TD-TC-006582.step1.purchase.json; step 2: test_data/TD-TC-006582.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL | business_scenario | request | TC-006583 |  | PASS | step 1: test_data/TD-TC-006583.step1.purchase.json; step 2: test_data/TD-TC-006583.step2.timeout-reversal.json; step 3: test_data/TD-TC-006583.step3.timeout-reversal.json; step 4: test_data/TD-TC-006583.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL | business_scenario | request | TC-006584 |  | PASS | step 1: test_data/TD-TC-006584.step1.purchase.json; step 2: test_data/TD-TC-006584.step2.reversal.json; step 3: test_data/TD-TC-006584.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL | business_scenario | request | TC-006585 |  | PASS | step 1: test_data/TD-TC-006585.step1.purchase.json; step 2: test_data/TD-TC-006585.step2.timeout-reversal.json; step 3: test_data/TD-TC-006585.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL | business_scenario | request | TC-006586 |  | PASS | step 1: test_data/TD-TC-006586.step1.purchase.json; step 2: test_data/TD-TC-006586.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL | business_scenario | request | TC-006587 |  | PASS | test_data/TD-TC-006587.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006734 |  | PASS | test_data/TD-TC-006734.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006735 |  | PASS | step 1: test_data/TD-TC-006735.step1.return.json; step 2: test_data/TD-TC-006735.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006736 |  | PASS | test_data/TD-TC-006736.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-006740 |  | PASS | test_data/TD-TC-006740.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-006741 |  | PASS | step 1: test_data/TD-TC-006741.step1.return.json; step 2: test_data/TD-TC-006741.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-006742 |  | PASS | test_data/TD-TC-006742.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-MAGSTRIPE | business_scenario | request | TC-006730 |  | PASS | test_data/TD-TC-006730.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-MAGSTRIPE | business_scenario | request | TC-006731 |  | PASS | step 1: test_data/TD-TC-006731.step1.return.json; step 2: test_data/TD-TC-006731.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-MAGSTRIPE | business_scenario | request | TC-006733 |  | PASS | step 1: test_data/TD-TC-006733.step1.return.json; step 2: test_data/TD-TC-006733.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-MANUAL | business_scenario | request | TC-006737 |  | PASS | test_data/TD-TC-006737.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-MANUAL | business_scenario | request | TC-006738 |  | PASS | step 1: test_data/TD-TC-006738.step1.return.json; step 2: test_data/TD-TC-006738.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-MANUAL | business_scenario | request | TC-006739 |  | PASS | test_data/TD-TC-006739.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006770 |  | PASS | test_data/TD-TC-006770.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006771 |  | PASS | step 1: test_data/TD-TC-006771.step1.sv-activation.json; step 2: test_data/TD-TC-006771.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006772 |  | PASS | test_data/TD-TC-006772.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-006776 |  | PASS | test_data/TD-TC-006776.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-006777 |  | PASS | step 1: test_data/TD-TC-006777.step1.sv-activation.json; step 2: test_data/TD-TC-006777.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-006778 |  | PASS | test_data/TD-TC-006778.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-MAGSTRIPE | business_scenario | request | TC-006767 |  | PASS | test_data/TD-TC-006767.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-MAGSTRIPE | business_scenario | request | TC-006768 |  | PASS | step 1: test_data/TD-TC-006768.step1.sv-activation.json; step 2: test_data/TD-TC-006768.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-MANUAL | business_scenario | request | TC-006773 |  | PASS | test_data/TD-TC-006773.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-MANUAL | business_scenario | request | TC-006774 |  | PASS | step 1: test_data/TD-TC-006774.step1.sv-activation.json; step 2: test_data/TD-TC-006774.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-MANUAL | business_scenario | request | TC-006775 |  | PASS | test_data/TD-TC-006775.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006794 |  | PASS | test_data/TD-TC-006794.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006795 |  | PASS | step 1: test_data/TD-TC-006795.step1.sv-balance-merge.json; step 2: test_data/TD-TC-006795.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006796 |  | PASS | test_data/TD-TC-006796.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-CONTACTLESS_MOBILE | business_scenario | request | TC-006800 |  | PASS | test_data/TD-TC-006800.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-CONTACTLESS_MOBILE | business_scenario | request | TC-006801 |  | PASS | step 1: test_data/TD-TC-006801.step1.sv-balance-merge.json; step 2: test_data/TD-TC-006801.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-CONTACTLESS_MOBILE | business_scenario | request | TC-006802 |  | PASS | test_data/TD-TC-006802.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-MAGSTRIPE | business_scenario | request | TC-006791 |  | PASS | test_data/TD-TC-006791.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-MAGSTRIPE | business_scenario | request | TC-006792 |  | PASS | step 1: test_data/TD-TC-006792.step1.sv-balance-merge.json; step 2: test_data/TD-TC-006792.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-MANUAL | business_scenario | request | TC-006797 |  | PASS | test_data/TD-TC-006797.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-MANUAL | business_scenario | request | TC-006798 |  | PASS | step 1: test_data/TD-TC-006798.step1.sv-balance-merge.json; step 2: test_data/TD-TC-006798.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-MANUAL | business_scenario | request | TC-006799 |  | PASS | test_data/TD-TC-006799.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006782 |  | PASS | test_data/TD-TC-006782.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006783 |  | PASS | step 1: test_data/TD-TC-006783.step1.sv-deactivation.json; step 2: test_data/TD-TC-006783.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006784 |  | PASS | test_data/TD-TC-006784.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-006788 |  | PASS | test_data/TD-TC-006788.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-006789 |  | PASS | step 1: test_data/TD-TC-006789.step1.sv-deactivation.json; step 2: test_data/TD-TC-006789.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-CONTACTLESS_MOBILE | business_scenario | request | TC-006790 |  | PASS | test_data/TD-TC-006790.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-MAGSTRIPE | business_scenario | request | TC-006779 |  | PASS | test_data/TD-TC-006779.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-MAGSTRIPE | business_scenario | request | TC-006780 |  | PASS | step 1: test_data/TD-TC-006780.step1.sv-deactivation.json; step 2: test_data/TD-TC-006780.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-MANUAL | business_scenario | request | TC-006785 |  | PASS | test_data/TD-TC-006785.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-MANUAL | business_scenario | request | TC-006786 |  | PASS | step 1: test_data/TD-TC-006786.step1.sv-deactivation.json; step 2: test_data/TD-TC-006786.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-MANUAL | business_scenario | request | TC-006787 |  | PASS | test_data/TD-TC-006787.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006818 |  | PASS | test_data/TD-TC-006818.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006819 |  | PASS | step 1: test_data/TD-TC-006819.step1.sv-recharge.json; step 2: test_data/TD-TC-006819.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006820 |  | PASS | test_data/TD-TC-006820.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-CONTACTLESS_MOBILE | business_scenario | request | TC-006824 |  | PASS | test_data/TD-TC-006824.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-CONTACTLESS_MOBILE | business_scenario | request | TC-006825 |  | PASS | step 1: test_data/TD-TC-006825.step1.sv-recharge.json; step 2: test_data/TD-TC-006825.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-CONTACTLESS_MOBILE | business_scenario | request | TC-006826 |  | PASS | test_data/TD-TC-006826.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-MAGSTRIPE | business_scenario | request | TC-006815 |  | PASS | test_data/TD-TC-006815.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-MAGSTRIPE | business_scenario | request | TC-006816 |  | PASS | step 1: test_data/TD-TC-006816.step1.sv-recharge.json; step 2: test_data/TD-TC-006816.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-MANUAL | business_scenario | request | TC-006821 |  | PASS | test_data/TD-TC-006821.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-MANUAL | business_scenario | request | TC-006822 |  | PASS | step 1: test_data/TD-TC-006822.step1.sv-recharge.json; step 2: test_data/TD-TC-006822.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-MANUAL | business_scenario | request | TC-006823 |  | PASS | test_data/TD-TC-006823.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006806 |  | PASS | test_data/TD-TC-006806.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006807 |  | PASS | step 1: test_data/TD-TC-006807.step1.sv-replace-card.json; step 2: test_data/TD-TC-006807.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006808 |  | PASS | test_data/TD-TC-006808.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-CONTACTLESS_MOBILE | business_scenario | request | TC-006812 |  | PASS | test_data/TD-TC-006812.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-CONTACTLESS_MOBILE | business_scenario | request | TC-006813 |  | PASS | step 1: test_data/TD-TC-006813.step1.sv-replace-card.json; step 2: test_data/TD-TC-006813.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-CONTACTLESS_MOBILE | business_scenario | request | TC-006814 |  | PASS | test_data/TD-TC-006814.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-MAGSTRIPE | business_scenario | request | TC-006803 |  | PASS | test_data/TD-TC-006803.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-MAGSTRIPE | business_scenario | request | TC-006804 |  | PASS | step 1: test_data/TD-TC-006804.step1.sv-replace-card.json; step 2: test_data/TD-TC-006804.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-MAGSTRIPE | business_scenario | request | TC-006828 |  | PASS | test_data/TD-TC-006828.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-MANUAL | business_scenario | request | TC-006809 |  | PASS | test_data/TD-TC-006809.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-MANUAL | business_scenario | request | TC-006810 |  | PASS | step 1: test_data/TD-TC-006810.step1.sv-replace-card.json; step 2: test_data/TD-TC-006810.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-MANUAL | business_scenario | request | TC-006811 |  | PASS | test_data/TD-TC-006811.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F436386C | BUYPASS ATL105 InComm Stored Value | TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-F436386C — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 InComm Stored Value
Segment `UNMAPPED` · Source page 511 · Derivation `business_requirement`

- **TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 InComm Stored Value Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006758** — BUYPASS ATL105 InComm Stored Value Account Verification – Contactless Magnetic Stripe — TC-006758 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006758.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-006759** — BUYPASS ATL105 InComm Stored Value Account Verification – Contactless Magnetic Stripe — TC-006759 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006759.step1.account-verification.json` — 4 segments, 44 elements (19 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-006759.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006759.step2.totals.json`
  - **TC-006760** — BUYPASS ATL105 InComm Stored Value Account Verification – Contactless Magnetic Stripe — TC-006760 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006760.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE** — BUYPASS ATL105 InComm Stored Value Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006764** — BUYPASS ATL105 InComm Stored Value Account Verification – Contactless Mobile Commerce Device — TC-006764 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006764.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-006765** — BUYPASS ATL105 InComm Stored Value Account Verification – Contactless Mobile Commerce Device — TC-006765 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006765.step1.account-verification.json` — 4 segments, 44 elements (19 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-006765.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006765.step2.totals.json`
  - **TC-006766** — BUYPASS ATL105 InComm Stored Value Account Verification – Contactless Mobile Commerce Device — TC-006766 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006766.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-MAGSTRIPE** — BUYPASS ATL105 InComm Stored Value Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006755** — BUYPASS ATL105 InComm Stored Value Account Verification – Magnetic Stripe — TC-006755 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006755.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-006756** — BUYPASS ATL105 InComm Stored Value Account Verification – Magnetic Stripe — TC-006756 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006756.step1.account-verification.json` — 4 segments, 44 elements (19 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-006756.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006756.step2.totals.json`
  - **TC-006757** — BUYPASS ATL105 InComm Stored Value Account Verification – Magnetic Stripe — TC-006757 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006757.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-MANUAL** — BUYPASS ATL105 InComm Stored Value Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006761** — BUYPASS ATL105 InComm Stored Value Account Verification – Manual / Keyed — TC-006761 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006761.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-006762** — BUYPASS ATL105 InComm Stored Value Account Verification – Manual / Keyed — TC-006762 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006762.step1.account-verification.json` — 4 segments, 44 elements (19 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-006762.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006762.step2.totals.json`
  - **TC-006763** — BUYPASS ATL105 InComm Stored Value Account Verification – Manual / Keyed — TC-006763 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006763.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-MANUAL@MCC_6051** — BUYPASS ATL105 InComm Stored Value Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-MANUAL@MCC_6211** — BUYPASS ATL105 InComm Stored Value Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006635** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006635 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006635.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006637** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006637 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006637.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006638** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006638 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006638.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006639** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006639 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006639.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006641** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006641 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006641.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006642** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006642 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006642.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006646** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006646 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006646.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006647** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006647 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006647.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006648** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006648 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006648.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006649** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006649 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006649.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006649.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006649.step2.cancellation.json`
  - **TC-006650** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006650 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006650.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006650.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006650.step2.completion.json`
  - **TC-006651** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006651 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006651.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006651.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006651.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-006651.step3.reversal.json`
  - **TC-006652** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006652 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006652.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006652.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006652.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006652.step3.timeout-reversal.json`
  - **TC-006653** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006653 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006653.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006653.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006653.step2.completion.json`
  - **TC-006654** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006654 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006654.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006654.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006654.step2.completion.json`
  - **TC-006655** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006655 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006655.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006655.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-006655.step2.split-tender.json`
  - **TC-006656** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006656 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006656.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006656.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006656.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-006656.step3.cancellation.json`
  - **TC-006657** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006657 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006657.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006657.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006657.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006657.step3.totals.json`
  - **TC-006658** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006658 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006658.step1.auth-only.json` — 4 segments, 71 elements (28 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006658.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006658.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006658.step3.totals.json`
  - **TC-006659** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006659 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006659.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006659.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006659.step2.totals.json`
  - **TC-006661** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006661 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006661.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006661.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006661.step2.completion.json`
  - **TC-006662** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006662 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006662.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006663** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006663 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006663.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006665** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe — TC-006665 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006665.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006698** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006698 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006698.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006700** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006700 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006700.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006701** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006701 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006701.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006702** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006702 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006702.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006704** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006704 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006704.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006705** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006705 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006705.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006709** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006709 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006709.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006710** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006710 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006710.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006711** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006711 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006711.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006712** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006712 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006712.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006713** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006713 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006713.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006713.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006713.step2.cancellation.json`
  - **TC-006714** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006714 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006714.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006714.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006714.step2.completion.json`
  - **TC-006715** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006715 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006715.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006715.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006715.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-006715.step3.reversal.json`
  - **TC-006716** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006716 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006716.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006716.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006716.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006716.step3.timeout-reversal.json`
  - **TC-006717** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006717 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006717.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006717.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006717.step2.completion.json`
  - **TC-006718** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006718 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006718.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006718.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006718.step2.completion.json`
  - **TC-006719** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006719 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006719.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006719.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-006719.step2.split-tender.json`
  - **TC-006720** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006720 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006720.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006720.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006720.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-006720.step3.cancellation.json`
  - **TC-006721** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006721 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006721.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006721.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006721.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006721.step3.totals.json`
  - **TC-006722** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006722 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006722.step1.auth-only.json` — 4 segments, 71 elements (28 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006722.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006722.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006722.step3.totals.json`
  - **TC-006723** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006723 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006723.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006723.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006723.step2.totals.json`
  - **TC-006725** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006725 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006725.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006725.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006725.step2.completion.json`
  - **TC-006726** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006726 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006726.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006727** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006727 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006727.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006729** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device — TC-006729 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006729.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006599** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006599 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006599.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006601** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006601 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006601.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006602** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006602 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006602.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006603** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006603 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006603.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006605** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006605 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006605.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006606** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006606 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006606.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006610** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006610 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006610.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006611** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006611 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006611.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006612** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006612 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006612.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006613** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006613 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006613.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006614** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006614 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006614.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006615** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006615 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006615.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006616** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006616 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006616.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006616.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006616.step2.cancellation.json`
  - **TC-006617** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006617 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006617.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006617.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006617.step2.completion.json`
  - **TC-006618** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006618 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006618.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006618.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006618.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-006618.step3.reversal.json`
  - **TC-006619** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006619 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006619.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006619.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006619.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006619.step3.timeout-reversal.json`
  - **TC-006620** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006620 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006620.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006620.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006620.step2.completion.json`
  - **TC-006621** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006621 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006621.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006621.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006621.step2.completion.json`
  - **TC-006622** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006622 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006622.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006622.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-006622.step2.split-tender.json`
  - **TC-006623** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006623 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006623.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006623.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006623.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-006623.step3.cancellation.json`
  - **TC-006624** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006624 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006624.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006624.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006624.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006624.step3.totals.json`
  - **TC-006625** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006625 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006625.step1.auth-only.json` — 4 segments, 71 elements (28 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006625.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006625.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006625.step3.totals.json`
  - **TC-006626** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006626 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006626.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006626.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006626.step2.totals.json`
  - **TC-006628** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006628 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006628.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006628.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006628.step2.completion.json`
  - **TC-006630** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006630 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006630.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006632** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006632 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006632.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006633** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006633 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006633.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006634** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe — TC-006634 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006634.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006666** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed — TC-006666 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006666.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006668** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed — TC-006668 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006668.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006669** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed — TC-006669 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006669.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006670** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed — TC-006670 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006670.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006672** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed — TC-006672 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006672.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006673** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed — TC-006673 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006673.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006677** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed — TC-006677 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006677.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006678** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed — TC-006678 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006678.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006679** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed — TC-006679 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006679.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006680** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed — TC-006680 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006680.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006681** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed — TC-006681 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006681.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006681.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006681.step2.cancellation.json`
  - **TC-006682** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed — TC-006682 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006682.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006682.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006682.step2.completion.json`
  - **TC-006683** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed — TC-006683 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006683.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006683.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006683.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-006683.step3.reversal.json`
  - **TC-006684** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed — TC-006684 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006684.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006684.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006684.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006684.step3.timeout-reversal.json`
  - **TC-006685** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed — TC-006685 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006685.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006685.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006685.step2.completion.json`
  - **TC-006686** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed — TC-006686 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006686.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006686.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006686.step2.completion.json`
  - **TC-006687** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed — TC-006687 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006687.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006687.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-006687.step2.split-tender.json`
  - **TC-006688** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed — TC-006688 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006688.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006688.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006688.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-006688.step3.cancellation.json`
  - **TC-006689** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed — TC-006689 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006689.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006689.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006689.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006689.step3.totals.json`
  - **TC-006690** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed — TC-006690 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006690.step1.auth-only.json` — 4 segments, 71 elements (28 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006690.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006690.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006690.step3.totals.json`
  - **TC-006691** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed — TC-006691 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006691.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006691.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006691.step2.totals.json`
  - **TC-006693** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed — TC-006693 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006693.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006693.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006693.step2.completion.json`
  - **TC-006694** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed — TC-006694 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006694.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006695** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed — TC-006695 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006695.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006697** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed — TC-006697 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006697.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006746** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Magnetic Stripe — TC-006746 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006746.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-006747** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Magnetic Stripe — TC-006747 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006747.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-006747.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006747.step2.totals.json`
  - **TC-006748** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Magnetic Stripe — TC-006748 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006748.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006752** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Mobile Commerce Device — TC-006752 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006752.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-006753** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Mobile Commerce Device — TC-006753 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006753.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-006753.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006753.step2.totals.json`
  - **TC-006754** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Mobile Commerce Device — TC-006754 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006754.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-006827** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Mobile Commerce Device — TC-006827 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006827.json` — 3 segments, 19 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006743** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Magnetic Stripe — TC-006743 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006743.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-006744** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Magnetic Stripe — TC-006744 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006744.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-006744.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006744.step2.totals.json`
- **TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MANUAL** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006749** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Manual / Keyed — TC-006749 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006749.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-006750** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Manual / Keyed — TC-006750 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006750.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-006750.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006750.step2.totals.json`
  - **TC-006751** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Manual / Keyed — TC-006751 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006751.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MANUAL@MCC_6051** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MANUAL@MCC_6211** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006565** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-006565 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006565.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006566** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-006566 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006566.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006567** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-006567 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006567.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006567.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006567.step2.reversal.json`
  - **TC-006568** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-006568 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006568.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006568.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006568.step2.timeout-reversal.json`
  - **TC-006569** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-006569 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006569.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006569.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006569.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-006569.step3.purchase.json`
  - **TC-006570** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-006570 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006570.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006570.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006570.step2.timeout-reversal.json`
  - **TC-006571** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-006571 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006571.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006571.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006571.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006571.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006571.step4.timeout-reversal.json`
  - **TC-006572** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-006572 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006572.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006572.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006572.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006572.step3.totals.json`
  - **TC-006573** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-006573 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006573.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006573.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006573.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006573.step3.totals.json`
  - **TC-006574** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-006574 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006574.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006574.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006574.step2.totals.json`
  - **TC-006576** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe — TC-006576 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006576.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006588** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-006588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006588.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006589** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-006589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006589.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006590** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-006590 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006590.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006590.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006590.step2.reversal.json`
  - **TC-006591** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-006591 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006591.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006591.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006591.step2.timeout-reversal.json`
  - **TC-006592** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-006592 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006592.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006592.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006592.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-006592.step3.purchase.json`
  - **TC-006593** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-006593 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006593.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006593.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006593.step2.timeout-reversal.json`
  - **TC-006594** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-006594 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006594.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006594.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006594.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006594.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006594.step4.timeout-reversal.json`
  - **TC-006595** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-006595 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006595.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006595.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006595.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006595.step3.totals.json`
  - **TC-006596** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-006596 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006596.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006596.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006596.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006596.step3.totals.json`
  - **TC-006597** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-006597 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006597.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006597.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006597.step2.totals.json`
  - **TC-006598** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device — TC-006598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006598.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006554** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Magnetic Stripe — TC-006554 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006554.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006555** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Magnetic Stripe — TC-006555 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006555.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006556** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Magnetic Stripe — TC-006556 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006556.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006556.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006556.step2.reversal.json`
  - **TC-006557** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Magnetic Stripe — TC-006557 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006557.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006557.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006557.step2.timeout-reversal.json`
  - **TC-006558** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Magnetic Stripe — TC-006558 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006558.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006558.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006558.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-006558.step3.purchase.json`
  - **TC-006559** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Magnetic Stripe — TC-006559 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006559.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006559.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006559.step2.timeout-reversal.json`
  - **TC-006560** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Magnetic Stripe — TC-006560 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006560.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006560.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006560.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006560.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006560.step4.timeout-reversal.json`
  - **TC-006561** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Magnetic Stripe — TC-006561 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006561.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006561.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006561.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006561.step3.totals.json`
  - **TC-006562** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Magnetic Stripe — TC-006562 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006562.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006562.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006562.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006562.step3.totals.json`
  - **TC-006563** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Magnetic Stripe — TC-006563 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006563.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006563.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006563.step2.totals.json`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006577** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed — TC-006577 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006577.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006578** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed — TC-006578 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006578.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006579** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed — TC-006579 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006579.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006579.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006579.step2.reversal.json`
  - **TC-006580** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed — TC-006580 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006580.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006580.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006580.step2.timeout-reversal.json`
  - **TC-006581** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed — TC-006581 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006581.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006581.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006581.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-006581.step3.purchase.json`
  - **TC-006582** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed — TC-006582 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006582.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006582.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006582.step2.timeout-reversal.json`
  - **TC-006583** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed — TC-006583 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006583.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006583.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006583.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006583.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006583.step4.timeout-reversal.json`
  - **TC-006584** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed — TC-006584 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006584.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006584.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006584.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006584.step3.totals.json`
  - **TC-006585** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed — TC-006585 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006585.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006585.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006585.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006585.step3.totals.json`
  - **TC-006586** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed — TC-006586 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006586.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006586.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006586.step2.totals.json`
  - **TC-006587** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed — TC-006587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006587.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006734** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Magnetic Stripe — TC-006734 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006734.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006735** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Magnetic Stripe — TC-006735 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006735.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006735.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006735.step2.totals.json`
  - **TC-006736** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Magnetic Stripe — TC-006736 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006736.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006740** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Mobile Commerce Device — TC-006740 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006740.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006741** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Mobile Commerce Device — TC-006741 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006741.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006741.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006741.step2.totals.json`
  - **TC-006742** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Mobile Commerce Device — TC-006742 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006742.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-MAGSTRIPE** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006730** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Magnetic Stripe — TC-006730 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006730.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006731** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Magnetic Stripe — TC-006731 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006731.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006731.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006731.step2.totals.json`
  - **TC-006733** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Magnetic Stripe — TC-006733 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006733.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006733.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-006733.step2.void-return.json`
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-MANUAL** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006737** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Manual / Keyed — TC-006737 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006737.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006738** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Manual / Keyed — TC-006738 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006738.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006738.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006738.step2.totals.json`
  - **TC-006739** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Manual / Keyed — TC-006739 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006739.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 InComm Stored Value Activate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006770** — BUYPASS ATL105 InComm Stored Value Activate – Contactless Magnetic Stripe — TC-006770 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006770.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006771** — BUYPASS ATL105 InComm Stored Value Activate – Contactless Magnetic Stripe — TC-006771 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006771.step1.sv-activation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_activation, Activate): `test_data/TD-TC-006771.step1.sv-activation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006771.step2.totals.json`
  - **TC-006772** — BUYPASS ATL105 InComm Stored Value Activate – Contactless Magnetic Stripe — TC-006772 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006772.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Activate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Activate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Activate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Activate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-CONTACTLESS_MOBILE** — BUYPASS ATL105 InComm Stored Value Activate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006776** — BUYPASS ATL105 InComm Stored Value Activate – Contactless Mobile Commerce Device — TC-006776 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006776.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006777** — BUYPASS ATL105 InComm Stored Value Activate – Contactless Mobile Commerce Device — TC-006777 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006777.step1.sv-activation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_activation, Activate): `test_data/TD-TC-006777.step1.sv-activation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006777.step2.totals.json`
  - **TC-006778** — BUYPASS ATL105 InComm Stored Value Activate – Contactless Mobile Commerce Device — TC-006778 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006778.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Activate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Activate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Activate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Activate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-MAGSTRIPE** — BUYPASS ATL105 InComm Stored Value Activate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006767** — BUYPASS ATL105 InComm Stored Value Activate – Magnetic Stripe — TC-006767 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006767.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006768** — BUYPASS ATL105 InComm Stored Value Activate – Magnetic Stripe — TC-006768 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006768.step1.sv-activation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_activation, Activate): `test_data/TD-TC-006768.step1.sv-activation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006768.step2.totals.json`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Activate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Activate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Activate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Activate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-MANUAL** — BUYPASS ATL105 InComm Stored Value Activate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006773** — BUYPASS ATL105 InComm Stored Value Activate – Manual / Keyed — TC-006773 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006773.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006774** — BUYPASS ATL105 InComm Stored Value Activate – Manual / Keyed — TC-006774 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006774.step1.sv-activation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_activation, Activate): `test_data/TD-TC-006774.step1.sv-activation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006774.step2.totals.json`
  - **TC-006775** — BUYPASS ATL105 InComm Stored Value Activate – Manual / Keyed — TC-006775 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006775.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = K079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Activate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-MANUAL@MCC_6051** — BUYPASS ATL105 InComm Stored Value Activate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-MANUAL@MCC_6211** — BUYPASS ATL105 InComm Stored Value Activate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_ACTIVATION-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Activate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 InComm Stored Value Balance Merge – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006794** — BUYPASS ATL105 InComm Stored Value Balance Merge – Contactless Magnetic Stripe — TC-006794 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006794.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-006795** — BUYPASS ATL105 InComm Stored Value Balance Merge – Contactless Magnetic Stripe — TC-006795 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006795.step1.sv-balance-merge.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_balance_merge, Balance Merge): `test_data/TD-TC-006795.step1.sv-balance-merge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006795.step2.totals.json`
  - **TC-006796** — BUYPASS ATL105 InComm Stored Value Balance Merge – Contactless Magnetic Stripe — TC-006796 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006796.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Balance Merge – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Balance Merge – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Balance Merge – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Balance Merge – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-CONTACTLESS_MOBILE** — BUYPASS ATL105 InComm Stored Value Balance Merge – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006800** — BUYPASS ATL105 InComm Stored Value Balance Merge – Contactless Mobile Commerce Device — TC-006800 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006800.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-006801** — BUYPASS ATL105 InComm Stored Value Balance Merge – Contactless Mobile Commerce Device — TC-006801 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006801.step1.sv-balance-merge.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_balance_merge, Balance Merge): `test_data/TD-TC-006801.step1.sv-balance-merge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006801.step2.totals.json`
  - **TC-006802** — BUYPASS ATL105 InComm Stored Value Balance Merge – Contactless Mobile Commerce Device — TC-006802 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006802.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Balance Merge – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Balance Merge – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Balance Merge – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Balance Merge – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-MAGSTRIPE** — BUYPASS ATL105 InComm Stored Value Balance Merge – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006791** — BUYPASS ATL105 InComm Stored Value Balance Merge – Magnetic Stripe — TC-006791 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006791.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-006792** — BUYPASS ATL105 InComm Stored Value Balance Merge – Magnetic Stripe — TC-006792 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006792.step1.sv-balance-merge.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_balance_merge, Balance Merge): `test_data/TD-TC-006792.step1.sv-balance-merge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006792.step2.totals.json`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Balance Merge – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Balance Merge – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Balance Merge – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Balance Merge – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-MANUAL** — BUYPASS ATL105 InComm Stored Value Balance Merge – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006797** — BUYPASS ATL105 InComm Stored Value Balance Merge – Manual / Keyed — TC-006797 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006797.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-006798** — BUYPASS ATL105 InComm Stored Value Balance Merge – Manual / Keyed — TC-006798 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006798.step1.sv-balance-merge.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_balance_merge, Balance Merge): `test_data/TD-TC-006798.step1.sv-balance-merge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006798.step2.totals.json`
  - **TC-006799** — BUYPASS ATL105 InComm Stored Value Balance Merge – Manual / Keyed — TC-006799 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006799.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = M079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Balance Merge – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-MANUAL@MCC_6051** — BUYPASS ATL105 InComm Stored Value Balance Merge – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-MANUAL@MCC_6211** — BUYPASS ATL105 InComm Stored Value Balance Merge – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_BALANCE_MERGE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Balance Merge – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 InComm Stored Value Deactivate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006782** — BUYPASS ATL105 InComm Stored Value Deactivate – Contactless Magnetic Stripe — TC-006782 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006782.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006783** — BUYPASS ATL105 InComm Stored Value Deactivate – Contactless Magnetic Stripe — TC-006783 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006783.step1.sv-deactivation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_deactivation, Deactivate): `test_data/TD-TC-006783.step1.sv-deactivation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006783.step2.totals.json`
  - **TC-006784** — BUYPASS ATL105 InComm Stored Value Deactivate – Contactless Magnetic Stripe — TC-006784 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006784.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Deactivate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Deactivate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Deactivate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Deactivate – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-CONTACTLESS_MOBILE** — BUYPASS ATL105 InComm Stored Value Deactivate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006788** — BUYPASS ATL105 InComm Stored Value Deactivate – Contactless Mobile Commerce Device — TC-006788 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006788.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006789** — BUYPASS ATL105 InComm Stored Value Deactivate – Contactless Mobile Commerce Device — TC-006789 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006789.step1.sv-deactivation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_deactivation, Deactivate): `test_data/TD-TC-006789.step1.sv-deactivation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006789.step2.totals.json`
  - **TC-006790** — BUYPASS ATL105 InComm Stored Value Deactivate – Contactless Mobile Commerce Device — TC-006790 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006790.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Deactivate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Deactivate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Deactivate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Deactivate – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-MAGSTRIPE** — BUYPASS ATL105 InComm Stored Value Deactivate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006779** — BUYPASS ATL105 InComm Stored Value Deactivate – Magnetic Stripe — TC-006779 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006779.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006780** — BUYPASS ATL105 InComm Stored Value Deactivate – Magnetic Stripe — TC-006780 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006780.step1.sv-deactivation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_deactivation, Deactivate): `test_data/TD-TC-006780.step1.sv-deactivation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006780.step2.totals.json`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Deactivate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Deactivate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Deactivate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Deactivate – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-MANUAL** — BUYPASS ATL105 InComm Stored Value Deactivate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006785** — BUYPASS ATL105 InComm Stored Value Deactivate – Manual / Keyed — TC-006785 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006785.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006786** — BUYPASS ATL105 InComm Stored Value Deactivate – Manual / Keyed — TC-006786 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006786.step1.sv-deactivation.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_deactivation, Deactivate): `test_data/TD-TC-006786.step1.sv-deactivation.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006786.step2.totals.json`
  - **TC-006787** — BUYPASS ATL105 InComm Stored Value Deactivate – Manual / Keyed — TC-006787 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006787.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = L079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Deactivate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-MANUAL@MCC_6051** — BUYPASS ATL105 InComm Stored Value Deactivate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-MANUAL@MCC_6211** — BUYPASS ATL105 InComm Stored Value Deactivate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_DEACTIVATION-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Deactivate – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 InComm Stored Value Recharge Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006818** — BUYPASS ATL105 InComm Stored Value Recharge Card – Contactless Magnetic Stripe — TC-006818 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006818.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006819** — BUYPASS ATL105 InComm Stored Value Recharge Card – Contactless Magnetic Stripe — TC-006819 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006819.step1.sv-recharge.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_recharge, Recharge Card): `test_data/TD-TC-006819.step1.sv-recharge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006819.step2.totals.json`
  - **TC-006820** — BUYPASS ATL105 InComm Stored Value Recharge Card – Contactless Magnetic Stripe — TC-006820 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006820.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Recharge Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Recharge Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Recharge Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Recharge Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-CONTACTLESS_MOBILE** — BUYPASS ATL105 InComm Stored Value Recharge Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006824** — BUYPASS ATL105 InComm Stored Value Recharge Card – Contactless Mobile Commerce Device — TC-006824 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006824.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006825** — BUYPASS ATL105 InComm Stored Value Recharge Card – Contactless Mobile Commerce Device — TC-006825 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006825.step1.sv-recharge.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_recharge, Recharge Card): `test_data/TD-TC-006825.step1.sv-recharge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006825.step2.totals.json`
  - **TC-006826** — BUYPASS ATL105 InComm Stored Value Recharge Card – Contactless Mobile Commerce Device — TC-006826 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006826.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Recharge Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Recharge Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Recharge Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Recharge Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-MAGSTRIPE** — BUYPASS ATL105 InComm Stored Value Recharge Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006815** — BUYPASS ATL105 InComm Stored Value Recharge Card – Magnetic Stripe — TC-006815 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006815.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006816** — BUYPASS ATL105 InComm Stored Value Recharge Card – Magnetic Stripe — TC-006816 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006816.step1.sv-recharge.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_recharge, Recharge Card): `test_data/TD-TC-006816.step1.sv-recharge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006816.step2.totals.json`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Recharge Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Recharge Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Recharge Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Recharge Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-MANUAL** — BUYPASS ATL105 InComm Stored Value Recharge Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006821** — BUYPASS ATL105 InComm Stored Value Recharge Card – Manual / Keyed — TC-006821 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006821.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006822** — BUYPASS ATL105 InComm Stored Value Recharge Card – Manual / Keyed — TC-006822 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006822.step1.sv-recharge.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (sv_recharge, Recharge Card): `test_data/TD-TC-006822.step1.sv-recharge.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006822.step2.totals.json`
  - **TC-006823** — BUYPASS ATL105 InComm Stored Value Recharge Card – Manual / Keyed — TC-006823 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006823.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Q079` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Recharge Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-MANUAL@MCC_6051** — BUYPASS ATL105 InComm Stored Value Recharge Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-MANUAL@MCC_6211** — BUYPASS ATL105 InComm Stored Value Recharge Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_RECHARGE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Recharge Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 InComm Stored Value Replace Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006806** — BUYPASS ATL105 InComm Stored Value Replace Card – Contactless Magnetic Stripe — TC-006806 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006806.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-006807** — BUYPASS ATL105 InComm Stored Value Replace Card – Contactless Magnetic Stripe — TC-006807 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006807.step1.sv-replace-card.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_replace_card, Replace Card): `test_data/TD-TC-006807.step1.sv-replace-card.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006807.step2.totals.json`
  - **TC-006808** — BUYPASS ATL105 InComm Stored Value Replace Card – Contactless Magnetic Stripe — TC-006808 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006808.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Replace Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Replace Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Replace Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Replace Card – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-CONTACTLESS_MOBILE** — BUYPASS ATL105 InComm Stored Value Replace Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006812** — BUYPASS ATL105 InComm Stored Value Replace Card – Contactless Mobile Commerce Device — TC-006812 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006812.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-006813** — BUYPASS ATL105 InComm Stored Value Replace Card – Contactless Mobile Commerce Device — TC-006813 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006813.step1.sv-replace-card.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_replace_card, Replace Card): `test_data/TD-TC-006813.step1.sv-replace-card.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006813.step2.totals.json`
  - **TC-006814** — BUYPASS ATL105 InComm Stored Value Replace Card – Contactless Mobile Commerce Device — TC-006814 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006814.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Replace Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Replace Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Replace Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Replace Card – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-MAGSTRIPE** — BUYPASS ATL105 InComm Stored Value Replace Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006803** — BUYPASS ATL105 InComm Stored Value Replace Card – Magnetic Stripe — TC-006803 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006803.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-006804** — BUYPASS ATL105 InComm Stored Value Replace Card – Magnetic Stripe — TC-006804 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006804.step1.sv-replace-card.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_replace_card, Replace Card): `test_data/TD-TC-006804.step1.sv-replace-card.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006804.step2.totals.json`
  - **TC-006828** — BUYPASS ATL105 InComm Stored Value Replace Card – Magnetic Stripe — TC-006828 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006828.json` — 3 segments, 22 elements (10 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 133` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Replace Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 InComm Stored Value Replace Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 InComm Stored Value Replace Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Replace Card – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-MANUAL** — BUYPASS ATL105 InComm Stored Value Replace Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006809** — BUYPASS ATL105 InComm Stored Value Replace Card – Manual / Keyed — TC-006809 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006809.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-006810** — BUYPASS ATL105 InComm Stored Value Replace Card – Manual / Keyed — TC-006810 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006810.step1.sv-replace-card.json` — 4 segments, 47 elements (21 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 051` (spec_derived, pNone)
    - Step 1 (sv_replace_card, Replace Card): `test_data/TD-TC-006810.step1.sv-replace-card.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006810.step2.totals.json`
  - **TC-006811** — BUYPASS ATL105 InComm Stored Value Replace Card – Manual / Keyed — TC-006811 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006811.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = N079` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 InComm Stored Value Replace Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-MANUAL@MCC_6051** — BUYPASS ATL105 InComm Stored Value Replace Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-MANUAL@MCC_6211** — BUYPASS ATL105 InComm Stored Value Replace Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-STORED_VALUE-INCOMM-SV_REPLACE_CARD-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 InComm Stored Value Replace Card – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
