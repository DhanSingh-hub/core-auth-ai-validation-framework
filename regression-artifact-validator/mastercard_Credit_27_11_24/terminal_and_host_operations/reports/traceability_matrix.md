# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `mastercard-credit-generated-0cdd09bc67` · Filter `mastercard-credit-generated` · Selection `{"br_kind": ["OPERATIONS"], "platform": ["BUYPASS"], "spec": ["ATL105"]}`
**Review status as of:** 2026-11-27T08:53:44.484698+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-11-27T08:53:46.000219+00:00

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
| Total scenarios / test cases | 9 / 213 |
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
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-CA-PUBLIC-KEY-FILE-LOAD-REQUEST | business_scenario | request | TC-010749 |  | PASS | test_data/TD-TC-010749.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-CA-PUBLIC-KEY-FILE-LOAD-REQUEST | business_scenario | request | TC-010750 |  | PASS | test_data/TD-TC-010750.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-COMMUNICATIONS-TEST-TRANSACTION-TYPE-900 | business_scenario | request | TC-010751 |  | PASS | test_data/TD-TC-010751.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010546 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010547 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010548 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010549 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010550 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010551 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010552 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010553 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010554 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010555 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010556 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010557 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010558 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010559 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010560 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010561 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010562 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010563 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010564 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010565 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010566 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010567 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010568 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010569 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010570 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010571 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010572 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010573 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010574 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010575 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010576 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010577 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010578 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010579 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010580 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010581 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010582 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010583 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010584 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010585 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010586 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010587 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010588 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010589 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010590 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010591 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010592 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010593 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010594 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010595 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010596 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010597 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010598 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010599 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010600 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010601 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010602 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010603 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010604 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010605 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010606 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010607 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010608 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010609 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010610 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010611 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010612 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010613 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010614 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010615 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010616 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010617 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010618 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010619 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010620 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010621 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010622 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010623 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010624 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010625 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010626 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010627 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010628 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010629 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010630 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010631 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010632 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010633 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010634 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010635 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010636 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010637 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010638 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010639 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010640 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010641 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010642 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010643 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010644 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010645 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010646 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010647 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010648 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010649 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010650 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010651 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010652 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010653 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010654 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010655 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010656 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010657 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010658 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010659 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010660 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010661 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010662 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010663 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010664 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010665 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010666 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010667 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010668 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010669 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010670 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010671 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010672 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010673 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010674 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010675 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010676 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010677 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010678 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010679 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010680 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010681 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010682 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010683 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010684 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010685 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010686 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010687 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010688 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010689 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010690 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010691 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010692 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010693 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010694 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010695 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010696 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010697 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010698 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010699 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010700 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010701 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010702 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010703 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010704 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010705 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010706 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010707 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010708 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010709 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010710 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010711 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010712 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010713 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010714 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR | business_scenario | request | TC-010715 |  | NOT_APPLICABLE |  | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DOWNLOADS-DOWNLINE-LOAD-REQUEST | business_scenario | request | TC-010752 |  | PASS | test_data/TD-TC-010752.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DOWNLOADS-DOWNLINE-LOAD-REQUEST | business_scenario | request | TC-010753 |  | PASS | test_data/TD-TC-010753.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DOWNLOADS-DOWNLINE-LOAD-REQUEST | business_scenario | request | TC-010754 |  | PASS | test_data/TD-TC-010754.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DOWNLOADS-DOWNLINE-LOAD-REQUEST | business_scenario | request | TC-010755 |  | PASS | test_data/TD-TC-010755.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DOWNLOADS-DOWNLINE-LOAD-REQUEST | business_scenario | request | TC-010756 |  | PASS | test_data/TD-TC-010756.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DOWNLOADS-DOWNLINE-LOAD-REQUEST | business_scenario | request | TC-010757 |  | PASS | test_data/TD-TC-010757.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-DOWNLOADS-DOWNLINE-LOAD-REQUEST | business_scenario | request | TC-010758 |  | PASS | step 1: test_data/TD-TC-010758.step1.purchase.json; step 2: test_data/TD-TC-010758.step2.table-load.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-ELECTRONIC-MAIL-REQUEST | business_scenario | request | TC-010729 |  | PASS | test_data/TD-TC-010729.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-ELECTRONIC-MAIL-REQUEST | business_scenario | request | TC-010730 |  | PASS | test_data/TD-TC-010730.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-ELECTRONIC-MAIL-REQUEST | business_scenario | request | TC-010731 |  | PASS | test_data/TD-TC-010731.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-ELECTRONIC-MAIL-REQUEST | business_scenario | request | TC-010732 |  | PASS | test_data/TD-TC-010732.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-ELECTRONIC-MAIL-REQUEST | business_scenario | request | TC-010733 |  | PASS | test_data/TD-TC-010733.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-ELECTRONIC-MAIL-REQUEST | business_scenario | request | TC-010734 |  | PASS | test_data/TD-TC-010734.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-ELECTRONIC-MAIL-REQUEST | business_scenario | request | TC-010735 |  | PASS | test_data/TD-TC-010735.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-ELECTRONIC-MAIL-REQUEST | business_scenario | request | TC-010736 |  | PASS | test_data/TD-TC-010736.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-PROPRIETARY-DATA-LOAD-REQUEST | business_scenario | request | TC-010737 |  | PASS | test_data/TD-TC-010737.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-PROPRIETARY-DATA-LOAD-REQUEST | business_scenario | request | TC-010738 |  | PASS | test_data/TD-TC-010738.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-PROPRIETARY-DATA-LOAD-REQUEST | business_scenario | request | TC-010739 |  | PASS | test_data/TD-TC-010739.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-PROPRIETARY-DATA-LOAD-REQUEST | business_scenario | request | TC-010740 |  | PASS | test_data/TD-TC-010740.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-PROPRIETARY-DATA-LOAD-REQUEST | business_scenario | request | TC-010741 |  | PASS | test_data/TD-TC-010741.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-PROPRIETARY-DATA-LOAD-REQUEST | business_scenario | request | TC-010742 |  | PASS | test_data/TD-TC-010742.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-PROPRIETARY-DATA-LOAD-REQUEST | business_scenario | request | TC-010743 |  | PASS | test_data/TD-TC-010743.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-PROPRIETARY-DATA-LOAD-REQUEST | business_scenario | request | TC-010744 |  | PASS | test_data/TD-TC-010744.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-PROPRIETARY-DATA-LOAD-REQUEST | business_scenario | request | TC-010745 |  | PASS | test_data/TD-TC-010745.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-PROPRIETARY-DATA-LOAD-REQUEST | business_scenario | request | TC-010746 |  | PASS | test_data/TD-TC-010746.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-TOTALS-REQUEST-PROMPT-CODE-990 | business_scenario | request | TC-010716 |  | PASS | test_data/TD-TC-010716.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-TOTALS-REQUEST-PROMPT-CODE-990 | business_scenario | request | TC-010717 |  | PASS | test_data/TD-TC-010717.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-TOTALS-REQUEST-PROMPT-CODE-990 | business_scenario | request | TC-010718 |  | PASS | test_data/TD-TC-010718.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-TOTALS-REQUEST-PROMPT-CODE-990 | business_scenario | request | TC-010719 |  | PASS | test_data/TD-TC-010719.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-TOTALS-REQUEST-PROMPT-CODE-990 | business_scenario | request | TC-010720 |  | PASS | test_data/TD-TC-010720.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-TOTALS-REQUEST-PROMPT-CODE-990 | business_scenario | request | TC-010721 |  | PASS | test_data/TD-TC-010721.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-TOTALS-REQUEST-PROMPT-CODE-990 | business_scenario | request | TC-010722 |  | REJECTED_FINAL | step 1: test_data/TD-TC-010722.step1.totals.json; step 2: test_data/TD-TC-010722.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-TOTALS-REQUEST-PROMPT-CODE-990 | business_scenario | request | TC-010723 |  | PASS | test_data/TD-TC-010723.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-TOTALS-REQUEST-PROMPT-CODE-990 | business_scenario | request | TC-010724 |  | PASS | test_data/TD-TC-010724.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-TOTALS-REQUEST-PROMPT-CODE-990 | business_scenario | request | TC-010725 |  | PASS | test_data/TD-TC-010725.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-TOTALS-REQUEST-PROMPT-CODE-990 | business_scenario | request | TC-010726 |  | REJECTED_FINAL | step 1: test_data/TD-TC-010726.step1.totals.json; step 2: test_data/TD-TC-010726.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-TOTALS-WITH-PROPRIETARY-DATA-LOAD-REQUEST-PROMPT-CODE-990 | business_scenario | request | TC-010727 |  | PASS | test_data/TD-TC-010727.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-TOTALS-WITH-PROPRIETARY-DATA-LOAD-REQUEST-PROMPT-CODE-990 | business_scenario | request | TC-010728 |  | PASS | test_data/TD-TC-010728.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-TRANSARMOR-KEY-LOAD-REQUEST | business_scenario | request | TC-010747 |  | PASS | test_data/TD-TC-010747.json | FULLY_TRACED | pending_review / pending_review / pending_review |
| BR-A0098BFB | BUYPASS ATL105 Terminal & Host Operations | TS-ATL105-OPERATIONS-TRANSARMOR-KEY-LOAD-REQUEST | business_scenario | request | TC-010748 |  | PASS | test_data/TD-TC-010748.json | FULLY_TRACED | pending_review / pending_review / pending_review |

## 5. Requirement detail

### BR-A0098BFB — FULLY_TRACED · review `pending_review`
> BUYPASS ATL105 Terminal & Host Operations
Segment `UNMAPPED` · Source page 77 · Derivation `business_requirement`

- **TS-ATL105-OPERATIONS-CA-PUBLIC-KEY-FILE-LOAD-REQUEST** — BUYPASS ATL105 Terminal & Host Operations CA Public Key File Load Request (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-010749** — BUYPASS ATL105 Terminal & Host Operations CA Public Key File Load Request — TC-010749 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010749.json` — 2 segments, 12 elements (6 provisional, 0 awaiting client value)
    - Key values: `132.CAPublicKeyFileChecksum = 2012091700000100000102171` (qe_sample_observed, pNone); `132.LoadType = K` (spec_derived, pNone); `132.SegmentLength = 088` (spec_derived, pNone); `132.SegmentType = 132` (spec_derived, pNone); `DS1.MessageFormatVersionIdentifier = ATL105` (spec_derived, pNone)
  - **TC-010750** — BUYPASS ATL105 Terminal & Host Operations CA Public Key File Load Request — TC-010750 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010750.json` — 2 segments, 12 elements (6 provisional, 0 awaiting client value)
    - Key values: `132.CAPublicKeyFileChecksum = 2012091700000100000102171` (qe_sample_observed, pNone); `132.LoadType = K` (spec_derived, pNone); `132.SegmentLength = 088` (spec_derived, pNone); `132.SegmentType = 132` (spec_derived, pNone); `DS1.MessageFormatVersionIdentifier = ATL105` (spec_derived, pNone)
- **TS-ATL105-OPERATIONS-COMMUNICATIONS-TEST-TRANSACTION-TYPE-900** — BUYPASS ATL105 Terminal & Host Operations Communications Test (Transaction Type 900) (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-010751** — BUYPASS ATL105 Terminal & Host Operations Communications Test (Transaction Type 900) — TC-010751 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010751.json` — 2 segments, 2 elements (0 provisional, 0 awaiting client value)
    - Key values: `COMMUNICATIONS_TEST_REQUEST.NetworkManagementMessage = COMMTEST` (spec_derived, pNone); `DS1.MessageFormatVersionIdentifier = ATL105` (spec_derived, pNone)
- **TS-ATL105-OPERATIONS-DEVICE-TERMINAL-BEHAVIOUR** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-010546** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010546 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010546 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010547** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010547 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010547 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010548** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010548 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010548 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010549** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010549 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010549 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010550** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010550 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010550 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010551** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010551 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010551 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010552** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010552 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010552 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010553** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010553 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010553 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010554** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010554 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010554 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010555** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010555 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010555 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010556** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010556 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010556 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010557** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010557 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010557 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010558** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010558 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010558 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010559** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010559 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010559 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010560** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010560 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010560 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010561** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010561 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010561 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010562** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010562 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010562 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010563** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010563 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010563 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010564** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010564 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010564 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010565** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010565 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010565 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010566** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010566 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010566 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010567** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010567 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010567 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010568** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010568 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010568 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010569** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010569 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010569 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010570** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010570 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010570 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010571** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010571 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010571 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010572** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010572 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010572 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010573** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010573 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010573 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010574** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010574 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010574 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010575** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010575 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010575 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010576** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010576 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010576 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010577** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010577 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010577 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010578** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010578 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010578 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010579** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010579 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010579 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010580** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010580 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010580 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010581** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010581 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010581 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010582** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010582 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010582 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010583** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010583 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010583 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010584** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010584 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010584 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010585** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010585 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010585 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010586** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010586 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010586 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010587** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010587 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010587 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010588** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010588 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010588 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010589** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010589 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010589 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010590** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010590 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010590 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010591** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010591 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010591 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010592** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010592 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010592 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010593** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010593 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010593 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010594** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010594 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010594 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010595** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010595 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010595 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010596** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010596 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010596 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010597** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010597 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010597 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010598** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010598 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010598 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010599** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010599 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010599 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010600** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010600 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010600 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010601** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010601 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010601 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010602** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010602 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010602 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010603** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010603 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010603 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010604** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010604 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010604 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010605** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010605 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010605 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010606** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010606 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010606 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010607** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010607 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010607 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010608** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010608 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010608 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010609** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010609 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010609 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010610** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010610 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010610 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010611** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010611 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010611 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010612** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010612 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010612 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010613** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010613 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010613 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010614** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010614 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010614 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010615** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010615 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010615 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010616** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010616 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010616 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010617** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010617 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010617 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010618** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010618 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010618 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010619** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010619 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010619 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010620** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010620 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010620 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010621** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010621 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010621 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010622** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010622 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010622 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010623** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010623 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010623 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010624** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010624 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010624 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010625** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010625 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010625 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010626** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010626 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010626 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010627** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010627 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010627 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010628** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010628 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010628 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010629** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010629 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010629 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010630** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010630 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010630 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010631** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010631 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010631 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010632** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010632 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010632 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010633** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010633 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010633 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010634** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010634 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010634 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010635** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010635 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010635 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010636** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010636 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010636 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010637** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010637 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010637 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010638** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010638 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010638 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010639** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010639 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010639 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010640** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010640 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010640 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010641** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010641 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010641 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010642** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010642 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010642 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010643** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010643 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010643 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010644** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010644 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010644 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010645** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010645 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010645 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010646** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010646 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010646 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010647** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010647 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010647 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010648** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010648 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010648 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010649** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010649 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010649 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010650** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010650 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010650 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010651** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010651 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010651 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010652** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010652 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010652 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010653** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010653 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010653 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010654** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010654 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010654 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010655** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010655 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010655 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010656** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010656 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010656 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010657** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010657 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010657 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010658** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010658 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010658 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010659** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010659 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010659 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010660** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010660 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010660 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010661** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010661 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010661 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010662** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010662 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010662 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010663** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010663 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010663 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010664** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010664 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010664 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010665** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010665 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010665 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010666** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010666 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010666 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010667** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010667 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010667 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010668** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010668 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010668 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010669** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010669 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010669 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010670** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010670 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010670 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010671** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010671 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010671 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010672** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010672 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010672 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010673** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010673 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010673 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010674** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010674 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010674 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010675** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010675 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010675 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010676** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010676 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010676 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010677** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010677 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010677 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010678** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010678 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010678 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010679** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010679 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010679 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010680** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010680 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010680 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010681** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010681 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010681 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010682** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010682 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010682 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010683** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010683 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010683 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010684** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010684 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010684 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010685** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010685 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010685 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010686** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010686 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010686 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010687** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010687 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010687 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010688** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010688 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010688 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010689** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010689 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010689 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010690** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010690 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010690 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010691** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010691 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010691 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010692** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010692 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010692 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010693** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010693 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010693 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010694** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010694 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010694 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010695** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010695 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010695 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010696** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010696 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010696 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010697** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010697 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010697 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010698** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010698 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010698 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010699** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010699 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010699 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010700** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010700 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010700 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010701** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010701 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010701 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010702** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010702 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010702 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010703** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010703 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010703 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010704** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010704 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010704 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010705** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010705 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010705 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010706** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010706 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010706 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010707** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010707 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010707 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010708** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010708 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010708 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010709** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010709 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010709 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010710** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010710 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010710 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010711** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010711 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010711 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010712** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010712 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010712 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010713** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010713 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010713 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010714** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010714 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010714 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-010715** — BUYPASS ATL105 Terminal & Host Operations Device & terminal behaviour — TC-010715 · `None` · verification `NOT_APPLICABLE` · review `pending_review`
    - Test data: _Expected test data file for TC-010715 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-OPERATIONS-DOWNLOADS-DOWNLINE-LOAD-REQUEST** — BUYPASS ATL105 Terminal & Host Operations Downloads (Downline Load Request) (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-010752** — BUYPASS ATL105 Terminal & Host Operations Downloads (Downline Load Request) — TC-010752 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010752.json` — 1 segments, 6 elements (4 provisional, 0 awaiting client value)
    - Key values: `TABLE_LOAD_REQUEST.InformationByte = ?` (spec_derived, pNone); `TABLE_LOAD_REQUEST.LoadType = P` (spec_derived, pNone); `TABLE_LOAD_REQUEST.FirmwareVersion = 28WCOQSF` (platform_default, pNone); `TABLE_LOAD_REQUEST.HardwareVersion = 6AGEDQY4` (platform_default, pNone); `TABLE_LOAD_REQUEST.SoftwareVersion = TVTTCAXW` (platform_default, pNone)
  - **TC-010753** — BUYPASS ATL105 Terminal & Host Operations Downloads (Downline Load Request) — TC-010753 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010753.json` — 1 segments, 3 elements (1 provisional, 0 awaiting client value)
    - Key values: `PHONE_LOAD_REQUEST.InformationByte = ?` (spec_derived, pNone); `PHONE_LOAD_REQUEST.LoadType = P` (spec_derived, pNone); `PHONE_LOAD_REQUEST.TerminalIdentifier = JX41894821001` (platform_default, pNone)
  - **TC-010754** — BUYPASS ATL105 Terminal & Host Operations Downloads (Downline Load Request) — TC-010754 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010754.json` — 1 segments, 3 elements (1 provisional, 0 awaiting client value)
    - Key values: `DATE_AND_TIME_LOAD_REQUEST.InformationByte = ?` (spec_derived, pNone); `DATE_AND_TIME_LOAD_REQUEST.LoadType = D` (spec_derived, pNone); `DATE_AND_TIME_LOAD_REQUEST.TerminalIdentifier = JX41894821001` (platform_default, pNone)
  - **TC-010755** — BUYPASS ATL105 Terminal & Host Operations Downloads (Downline Load Request) — TC-010755 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010755.json` — 1 segments, 6 elements (4 provisional, 0 awaiting client value)
    - Key values: `SOFTWARE_LOAD_REQUEST.InformationByte = ?` (spec_derived, pNone); `SOFTWARE_LOAD_REQUEST.LoadType = P` (spec_derived, pNone); `SOFTWARE_LOAD_REQUEST.FirmwareVersion = 5RK9B8QS` (platform_default, pNone); `SOFTWARE_LOAD_REQUEST.HardwareVersion = W3SOAZVJ` (platform_default, pNone); `SOFTWARE_LOAD_REQUEST.SoftwareVersion = WSBB6ETC` (platform_default, pNone)
  - **TC-010756** — BUYPASS ATL105 Terminal & Host Operations Downloads (Downline Load Request) — TC-010756 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010756.json` — 1 segments, 7 elements (4 provisional, 0 awaiting client value)
    - Key values: `MONERIS_KEY_LOAD_REQUEST.InformationByte = ?` (spec_derived, pNone); `MONERIS_KEY_LOAD_REQUEST.LoadSubtype = M` (spec_derived, pNone); `MONERIS_KEY_LOAD_REQUEST.LoadType = K` (spec_derived, pNone); `MONERIS_KEY_LOAD_REQUEST.MonerisMerchantID = KC3M9G7VAO3RU` (platform_default, pNone); `MONERIS_KEY_LOAD_REQUEST.MonerisTerminalIdentifier = JWMSF4Z5` (platform_default, pNone)
  - **TC-010757** — BUYPASS ATL105 Terminal & Host Operations Downloads (Downline Load Request) — TC-010757 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010757.json` — 1 segments, 6 elements (4 provisional, 0 awaiting client value)
    - Key values: `TABLE_LOAD_REQUEST.InformationByte = ?` (spec_derived, pNone); `TABLE_LOAD_REQUEST.LoadType = P` (spec_derived, pNone); `TABLE_LOAD_REQUEST.FirmwareVersion = 28WCOQSF` (platform_default, pNone); `TABLE_LOAD_REQUEST.HardwareVersion = 6AGEDQY4` (platform_default, pNone); `TABLE_LOAD_REQUEST.SoftwareVersion = TVTTCAXW` (platform_default, pNone)
  - **TC-010758** — BUYPASS ATL105 Terminal & Host Operations Downloads (Downline Load Request) — TC-010758 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010758.step1.purchase.json` — 5 segments, 38 elements (14 provisional, 0 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010758.step1.purchase.json`
    - Step 2 (table_load, OP_TABLE_LOAD): `test_data/TD-TC-010758.step2.table-load.json`
- **TS-ATL105-OPERATIONS-ELECTRONIC-MAIL-REQUEST** — BUYPASS ATL105 Terminal & Host Operations Electronic Mail Request (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-010729** — BUYPASS ATL105 Terminal & Host Operations Electronic Mail Request — TC-010729 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010729.json` — 2 segments, 9 elements (3 provisional, 0 awaiting client value)
    - Key values: `109.InformationByte = 0` (qe_sample_observed, pNone); `109.PromptCode = 981` (spec_derived, pNone); `109.SegmentLength = 046` (spec_derived, pNone); `109.SegmentType = 109` (spec_derived, pNone); `DS1.MessageFormatVersionIdentifier = ATL105` (spec_derived, pNone)
  - **TC-010730** — BUYPASS ATL105 Terminal & Host Operations Electronic Mail Request — TC-010730 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010730.json` — 2 segments, 9 elements (3 provisional, 0 awaiting client value)
    - Key values: `109.InformationByte = 0` (qe_sample_observed, pNone); `109.PromptCode = 996` (spec_derived, pNone); `109.SegmentLength = 046` (spec_derived, pNone); `109.SegmentType = 109` (spec_derived, pNone); `DS1.MessageFormatVersionIdentifier = ATL105` (spec_derived, pNone)
  - **TC-010731** — BUYPASS ATL105 Terminal & Host Operations Electronic Mail Request — TC-010731 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010731.json` — 2 segments, 9 elements (3 provisional, 0 awaiting client value)
    - Key values: `109.InformationByte = 0` (qe_sample_observed, pNone); `109.PromptCode = 997` (spec_derived, pNone); `109.SegmentLength = 046` (spec_derived, pNone); `109.SegmentType = 109` (spec_derived, pNone); `DS1.MessageFormatVersionIdentifier = ATL105` (spec_derived, pNone)
  - **TC-010732** — BUYPASS ATL105 Terminal & Host Operations Electronic Mail Request — TC-010732 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010732.json` — 2 segments, 9 elements (3 provisional, 0 awaiting client value)
    - Key values: `109.InformationByte = 0` (qe_sample_observed, pNone); `109.PromptCode = 995` (spec_derived, pNone); `109.SegmentLength = 046` (spec_derived, pNone); `109.SegmentType = 109` (spec_derived, pNone); `DS1.MessageFormatVersionIdentifier = ATL105` (spec_derived, pNone)
  - **TC-010733** — BUYPASS ATL105 Terminal & Host Operations Electronic Mail Request — TC-010733 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010733.json` — 2 segments, 9 elements (3 provisional, 0 awaiting client value)
    - Key values: `109.InformationByte = 0` (qe_sample_observed, pNone); `109.PromptCode = 981` (spec_derived, pNone); `109.SegmentLength = 046` (spec_derived, pNone); `109.SegmentType = 109` (spec_derived, pNone); `DS1.MessageFormatVersionIdentifier = ATL105` (spec_derived, pNone)
  - **TC-010734** — BUYPASS ATL105 Terminal & Host Operations Electronic Mail Request — TC-010734 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010734.json` — 2 segments, 9 elements (3 provisional, 0 awaiting client value)
    - Key values: `109.InformationByte = 0` (qe_sample_observed, pNone); `109.PromptCode = 996` (spec_derived, pNone); `109.SegmentLength = 046` (spec_derived, pNone); `109.SegmentType = 109` (spec_derived, pNone); `DS1.MessageFormatVersionIdentifier = ATL105` (spec_derived, pNone)
  - **TC-010735** — BUYPASS ATL105 Terminal & Host Operations Electronic Mail Request — TC-010735 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010735.json` — 2 segments, 9 elements (3 provisional, 0 awaiting client value)
    - Key values: `109.InformationByte = 0` (qe_sample_observed, pNone); `109.PromptCode = 997` (spec_derived, pNone); `109.SegmentLength = 046` (spec_derived, pNone); `109.SegmentType = 109` (spec_derived, pNone); `DS1.MessageFormatVersionIdentifier = ATL105` (spec_derived, pNone)
  - **TC-010736** — BUYPASS ATL105 Terminal & Host Operations Electronic Mail Request — TC-010736 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010736.json` — 2 segments, 9 elements (3 provisional, 0 awaiting client value)
    - Key values: `109.InformationByte = 0` (qe_sample_observed, pNone); `109.PromptCode = 995` (spec_derived, pNone); `109.SegmentLength = 046` (spec_derived, pNone); `109.SegmentType = 109` (spec_derived, pNone); `DS1.MessageFormatVersionIdentifier = ATL105` (spec_derived, pNone)
- **TS-ATL105-OPERATIONS-PROPRIETARY-DATA-LOAD-REQUEST** — BUYPASS ATL105 Terminal & Host Operations Proprietary Data Load Request (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-010737** — BUYPASS ATL105 Terminal & Host Operations Proprietary Data Load Request — TC-010737 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010737.json` — 2 segments, 14 elements (6 provisional, 0 awaiting client value)
    - Key values: `118.InformationByte = 0` (qe_sample_observed, pNone); `118.PromptCode = 901` (spec_derived, pNone); `118.SegmentLength = 0193` (spec_derived, pNone); `118.SegmentType = 118` (spec_derived, pNone); `DS1.MessageFormatVersionIdentifier = ATL105` (spec_derived, pNone)
  - **TC-010738** — BUYPASS ATL105 Terminal & Host Operations Proprietary Data Load Request — TC-010738 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010738.json` — 2 segments, 14 elements (6 provisional, 0 awaiting client value)
    - Key values: `118.InformationByte = 0` (qe_sample_observed, pNone); `118.PromptCode = 902` (spec_derived, pNone); `118.SegmentLength = 0193` (spec_derived, pNone); `118.SegmentType = 118` (spec_derived, pNone); `DS1.MessageFormatVersionIdentifier = ATL105` (spec_derived, pNone)
  - **TC-010739** — BUYPASS ATL105 Terminal & Host Operations Proprietary Data Load Request — TC-010739 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010739.json` — 2 segments, 14 elements (6 provisional, 0 awaiting client value)
    - Key values: `118.InformationByte = 0` (qe_sample_observed, pNone); `118.PromptCode = 903` (spec_derived, pNone); `118.SegmentLength = 0193` (spec_derived, pNone); `118.SegmentType = 118` (spec_derived, pNone); `DS1.MessageFormatVersionIdentifier = ATL105` (spec_derived, pNone)
  - **TC-010740** — BUYPASS ATL105 Terminal & Host Operations Proprietary Data Load Request — TC-010740 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010740.json` — 2 segments, 14 elements (6 provisional, 0 awaiting client value)
    - Key values: `118.InformationByte = 0` (qe_sample_observed, pNone); `118.PromptCode = 904` (spec_derived, pNone); `118.SegmentLength = 0193` (spec_derived, pNone); `118.SegmentType = 118` (spec_derived, pNone); `DS1.MessageFormatVersionIdentifier = ATL105` (spec_derived, pNone)
  - **TC-010741** — BUYPASS ATL105 Terminal & Host Operations Proprietary Data Load Request — TC-010741 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010741.json` — 2 segments, 14 elements (6 provisional, 0 awaiting client value)
    - Key values: `118.InformationByte = 0` (qe_sample_observed, pNone); `118.PromptCode = 905` (spec_derived, pNone); `118.SegmentLength = 0193` (spec_derived, pNone); `118.SegmentType = 118` (spec_derived, pNone); `DS1.MessageFormatVersionIdentifier = ATL105` (spec_derived, pNone)
  - **TC-010742** — BUYPASS ATL105 Terminal & Host Operations Proprietary Data Load Request — TC-010742 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010742.json` — 2 segments, 14 elements (6 provisional, 0 awaiting client value)
    - Key values: `118.InformationByte = 0` (qe_sample_observed, pNone); `118.PromptCode = 901` (spec_derived, pNone); `118.SegmentLength = 0193` (spec_derived, pNone); `118.SegmentType = 118` (spec_derived, pNone); `DS1.MessageFormatVersionIdentifier = ATL105` (spec_derived, pNone)
  - **TC-010743** — BUYPASS ATL105 Terminal & Host Operations Proprietary Data Load Request — TC-010743 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010743.json` — 2 segments, 14 elements (6 provisional, 0 awaiting client value)
    - Key values: `118.InformationByte = 0` (qe_sample_observed, pNone); `118.PromptCode = 902` (spec_derived, pNone); `118.SegmentLength = 0193` (spec_derived, pNone); `118.SegmentType = 118` (spec_derived, pNone); `DS1.MessageFormatVersionIdentifier = ATL105` (spec_derived, pNone)
  - **TC-010744** — BUYPASS ATL105 Terminal & Host Operations Proprietary Data Load Request — TC-010744 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010744.json` — 2 segments, 14 elements (6 provisional, 0 awaiting client value)
    - Key values: `118.InformationByte = 0` (qe_sample_observed, pNone); `118.PromptCode = 903` (spec_derived, pNone); `118.SegmentLength = 0193` (spec_derived, pNone); `118.SegmentType = 118` (spec_derived, pNone); `DS1.MessageFormatVersionIdentifier = ATL105` (spec_derived, pNone)
  - **TC-010745** — BUYPASS ATL105 Terminal & Host Operations Proprietary Data Load Request — TC-010745 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010745.json` — 2 segments, 14 elements (6 provisional, 0 awaiting client value)
    - Key values: `118.InformationByte = 0` (qe_sample_observed, pNone); `118.PromptCode = 904` (spec_derived, pNone); `118.SegmentLength = 0193` (spec_derived, pNone); `118.SegmentType = 118` (spec_derived, pNone); `DS1.MessageFormatVersionIdentifier = ATL105` (spec_derived, pNone)
  - **TC-010746** — BUYPASS ATL105 Terminal & Host Operations Proprietary Data Load Request — TC-010746 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010746.json` — 2 segments, 14 elements (6 provisional, 0 awaiting client value)
    - Key values: `118.InformationByte = 0` (qe_sample_observed, pNone); `118.PromptCode = 905` (spec_derived, pNone); `118.SegmentLength = 0193` (spec_derived, pNone); `118.SegmentType = 118` (spec_derived, pNone); `DS1.MessageFormatVersionIdentifier = ATL105` (spec_derived, pNone)
- **TS-ATL105-OPERATIONS-TOTALS-REQUEST-PROMPT-CODE-990** — BUYPASS ATL105 Terminal & Host Operations Totals Request (Prompt Code 990) (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-010716** — BUYPASS ATL105 Terminal & Host Operations Totals Request (Prompt Code 990) — TC-010716 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010716.json` — 2 segments, 14 elements (6 provisional, 0 awaiting client value)
    - Key values: `105.GrandTotal = 00000000` (spec_derived, pNone); `105.InformationByte = 0` (qe_sample_observed, pNone); `105.PromptCode = 990` (spec_derived, pNone); `105.SegmentLength = 084` (spec_derived, pNone); `105.SegmentType = 105` (spec_derived, pNone)
  - **TC-010717** — BUYPASS ATL105 Terminal & Host Operations Totals Request (Prompt Code 990) — TC-010717 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010717.json` — 2 segments, 14 elements (6 provisional, 0 awaiting client value)
    - Key values: `105.GrandTotal = 00000000` (spec_derived, pNone); `105.InformationByte = 0` (qe_sample_observed, pNone); `105.PromptCode = 990` (spec_derived, pNone); `105.SegmentLength = 084` (spec_derived, pNone); `105.SegmentType = 105` (spec_derived, pNone)
  - **TC-010718** — BUYPASS ATL105 Terminal & Host Operations Totals Request (Prompt Code 990) — TC-010718 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010718.json` — 2 segments, 14 elements (6 provisional, 0 awaiting client value)
    - Key values: `105.GrandTotal = 00000000` (spec_derived, pNone); `105.InformationByte = 0` (qe_sample_observed, pNone); `105.PromptCode = 990` (spec_derived, pNone); `105.SegmentLength = 084` (spec_derived, pNone); `105.SegmentType = 105` (spec_derived, pNone)
  - **TC-010719** — BUYPASS ATL105 Terminal & Host Operations Totals Request (Prompt Code 990) — TC-010719 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010719.json` — 2 segments, 14 elements (6 provisional, 0 awaiting client value)
    - Key values: `105.GrandTotal = 00000000` (spec_derived, pNone); `105.InformationByte = 0` (qe_sample_observed, pNone); `105.PromptCode = 990` (spec_derived, pNone); `105.SegmentLength = 084` (spec_derived, pNone); `105.SegmentType = 105` (spec_derived, pNone)
  - **TC-010720** — BUYPASS ATL105 Terminal & Host Operations Totals Request (Prompt Code 990) — TC-010720 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010720.json` — 2 segments, 14 elements (6 provisional, 0 awaiting client value)
    - Key values: `105.GrandTotal = 00000000` (spec_derived, pNone); `105.InformationByte = 0` (qe_sample_observed, pNone); `105.PromptCode = 990` (spec_derived, pNone); `105.SegmentLength = 084` (spec_derived, pNone); `105.SegmentType = 105` (spec_derived, pNone)
  - **TC-010721** — BUYPASS ATL105 Terminal & Host Operations Totals Request (Prompt Code 990) — TC-010721 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010721.json` — 2 segments, 14 elements (6 provisional, 0 awaiting client value)
    - Key values: `105.GrandTotal = 00000000` (spec_derived, pNone); `105.InformationByte = 0` (qe_sample_observed, pNone); `105.PromptCode = 990` (spec_derived, pNone); `105.SegmentLength = 084` (spec_derived, pNone); `105.SegmentType = 105` (spec_derived, pNone)
  - **TC-010722** — BUYPASS ATL105 Terminal & Host Operations Totals Request (Prompt Code 990) — TC-010722 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-010722.step1.totals.json` — 2 segments, 31 elements (15 provisional, 3 awaiting client value)
    - Key values: `105.GrandTotal = 00000000` (spec_derived, pNone); `105.InformationByte = 0` (qe_sample_observed, pNone); `105.SegmentLength = 084` (spec_derived, pNone); `105.SegmentType = 105` (spec_derived, pNone); `DS1.MessageFormatVersionIdentifier = ATL105` (spec_derived, pNone)
    - Step 1 (totals, OP_TOTALS): `test_data/TD-TC-010722.step1.totals.json`
    - Step 2 (totals, OP_TOTALS): `test_data/TD-TC-010722.step2.totals.json`
  - **TC-010723** — BUYPASS ATL105 Terminal & Host Operations Totals Request (Prompt Code 990) — TC-010723 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010723.json` — 2 segments, 14 elements (6 provisional, 0 awaiting client value)
    - Key values: `105.GrandTotal = 00000000` (spec_derived, pNone); `105.InformationByte = 0` (qe_sample_observed, pNone); `105.PromptCode = 990` (spec_derived, pNone); `105.SegmentLength = 084` (spec_derived, pNone); `105.SegmentType = 105` (spec_derived, pNone)
  - **TC-010724** — BUYPASS ATL105 Terminal & Host Operations Totals Request (Prompt Code 990) — TC-010724 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010724.json` — 2 segments, 14 elements (6 provisional, 0 awaiting client value)
    - Key values: `105.GrandTotal = 00000000` (spec_derived, pNone); `105.InformationByte = 0` (qe_sample_observed, pNone); `105.PromptCode = 990` (spec_derived, pNone); `105.SegmentLength = 084` (spec_derived, pNone); `105.SegmentType = 105` (spec_derived, pNone)
  - **TC-010725** — BUYPASS ATL105 Terminal & Host Operations Totals Request (Prompt Code 990) — TC-010725 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010725.json` — 2 segments, 14 elements (6 provisional, 0 awaiting client value)
    - Key values: `105.GrandTotal = 00000000` (spec_derived, pNone); `105.InformationByte = 0` (qe_sample_observed, pNone); `105.PromptCode = 990` (spec_derived, pNone); `105.SegmentLength = 084` (spec_derived, pNone); `105.SegmentType = 105` (spec_derived, pNone)
  - **TC-010726** — BUYPASS ATL105 Terminal & Host Operations Totals Request (Prompt Code 990) — TC-010726 · `None` · verification `REJECTED_FINAL` · review `pending_review`
    - Test data: `test_data/TD-TC-010726.step1.totals.json` — 2 segments, 31 elements (15 provisional, 3 awaiting client value)
    - Key values: `105.GrandTotal = 00000000` (spec_derived, pNone); `105.InformationByte = 0` (qe_sample_observed, pNone); `105.SegmentLength = 084` (spec_derived, pNone); `105.SegmentType = 105` (spec_derived, pNone); `DS1.MessageFormatVersionIdentifier = ATL105` (spec_derived, pNone)
    - Step 1 (totals, OP_TOTALS): `test_data/TD-TC-010726.step1.totals.json`
    - Step 2 (totals, OP_TOTALS): `test_data/TD-TC-010726.step2.totals.json`
- **TS-ATL105-OPERATIONS-TOTALS-WITH-PROPRIETARY-DATA-LOAD-REQUEST-PROMPT-CODE-990** — BUYPASS ATL105 Terminal & Host Operations Totals with Proprietary Data Load Request (Prompt Code 990) (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-010727** — BUYPASS ATL105 Terminal & Host Operations Totals with Proprietary Data Load Request (Prompt Code 990) — TC-010727 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010727.json` — 2 segments, 19 elements (7 provisional, 0 awaiting client value)
    - Key values: `119.InformationByte = 0` (qe_sample_observed, pNone); `119.PromptCode = 990` (spec_derived, pNone); `119.SegmentLength = 153` (spec_derived, pNone); `119.SegmentType = 119` (spec_derived, pNone); `119.TotalsDate = 333333` (spec_derived, pNone)
  - **TC-010728** — BUYPASS ATL105 Terminal & Host Operations Totals with Proprietary Data Load Request (Prompt Code 990) — TC-010728 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010728.json` — 2 segments, 19 elements (7 provisional, 0 awaiting client value)
    - Key values: `119.InformationByte = 0` (qe_sample_observed, pNone); `119.PromptCode = 990` (spec_derived, pNone); `119.SegmentLength = 153` (spec_derived, pNone); `119.SegmentType = 119` (spec_derived, pNone); `119.TotalsDate = 333333` (spec_derived, pNone)
- **TS-ATL105-OPERATIONS-TRANSARMOR-KEY-LOAD-REQUEST** — BUYPASS ATL105 Terminal & Host Operations TransArmor Key Load Request (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-010747** — BUYPASS ATL105 Terminal & Host Operations TransArmor Key Load Request — TC-010747 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010747.json` — 2 segments, 10 elements (5 provisional, 0 awaiting client value)
    - Key values: `116.LoadType = K` (spec_derived, pNone); `116.SegmentLength = 059` (spec_derived, pNone); `116.SegmentType = 116` (spec_derived, pNone); `DS1.MessageFormatVersionIdentifier = ATL105` (spec_derived, pNone); `DS1.NumberofSegments = 01` (spec_derived, pNone)
  - **TC-010748** — BUYPASS ATL105 Terminal & Host Operations TransArmor Key Load Request — TC-010748 · `None` · verification `PASS` · review `pending_review`
    - Test data: `test_data/TD-TC-010748.json` — 2 segments, 10 elements (5 provisional, 0 awaiting client value)
    - Key values: `116.LoadType = K` (spec_derived, pNone); `116.SegmentLength = 059` (spec_derived, pNone); `116.SegmentType = 116` (spec_derived, pNone); `DS1.MessageFormatVersionIdentifier = ATL105` (spec_derived, pNone); `DS1.NumberofSegments = 01` (spec_derived, pNone)

## 6. Orphans and unresolved links

**Test cases whose test data file did not resolve:**
- `TC-010546`
- `TC-010547`
- `TC-010548`
- `TC-010549`
- `TC-010550`
- `TC-010551`
- `TC-010552`
- `TC-010553`
- `TC-010554`
- `TC-010555`
- `TC-010556`
- `TC-010557`
- `TC-010558`
- `TC-010559`
- `TC-010560`
- `TC-010561`
- `TC-010562`
- `TC-010563`
- `TC-010564`
- `TC-010565`
- `TC-010566`
- `TC-010567`
- `TC-010568`
- `TC-010569`
- `TC-010570`
- `TC-010571`
- `TC-010572`
- `TC-010573`
- `TC-010574`
- `TC-010575`
- `TC-010576`
- `TC-010577`
- `TC-010578`
- `TC-010579`
- `TC-010580`
- `TC-010581`
- `TC-010582`
- `TC-010583`
- `TC-010584`
- `TC-010585`
- `TC-010586`
- `TC-010587`
- `TC-010588`
- `TC-010589`
- `TC-010590`
- `TC-010591`
- `TC-010592`
- `TC-010593`
- `TC-010594`
- `TC-010595`
- `TC-010596`
- `TC-010597`
- `TC-010598`
- `TC-010599`
- `TC-010600`
- `TC-010601`
- `TC-010602`
- `TC-010603`
- `TC-010604`
- `TC-010605`
- `TC-010606`
- `TC-010607`
- `TC-010608`
- `TC-010609`
- `TC-010610`
- `TC-010611`
- `TC-010612`
- `TC-010613`
- `TC-010614`
- `TC-010615`
- `TC-010616`
- `TC-010617`
- `TC-010618`
- `TC-010619`
- `TC-010620`
- `TC-010621`
- `TC-010622`
- `TC-010623`
- `TC-010624`
- `TC-010625`
- `TC-010626`
- `TC-010627`
- `TC-010628`
- `TC-010629`
- `TC-010630`
- `TC-010631`
- `TC-010632`
- `TC-010633`
- `TC-010634`
- `TC-010635`
- `TC-010636`
- `TC-010637`
- `TC-010638`
- `TC-010639`
- `TC-010640`
- `TC-010641`
- `TC-010642`
- `TC-010643`
- `TC-010644`
- `TC-010645`
- `TC-010646`
- `TC-010647`
- `TC-010648`
- `TC-010649`
- `TC-010650`
- `TC-010651`
- `TC-010652`
- `TC-010653`
- `TC-010654`
- `TC-010655`
- `TC-010656`
- `TC-010657`
- `TC-010658`
- `TC-010659`
- `TC-010660`
- `TC-010661`
- `TC-010662`
- `TC-010663`
- `TC-010664`
- `TC-010665`
- `TC-010666`
- `TC-010667`
- `TC-010668`
- `TC-010669`
- `TC-010670`
- `TC-010671`
- `TC-010672`
- `TC-010673`
- `TC-010674`
- `TC-010675`
- `TC-010676`
- `TC-010677`
- `TC-010678`
- `TC-010679`
- `TC-010680`
- `TC-010681`
- `TC-010682`
- `TC-010683`
- `TC-010684`
- `TC-010685`
- `TC-010686`
- `TC-010687`
- `TC-010688`
- `TC-010689`
- `TC-010690`
- `TC-010691`
- `TC-010692`
- `TC-010693`
- `TC-010694`
- `TC-010695`
- `TC-010696`
- `TC-010697`
- `TC-010698`
- `TC-010699`
- `TC-010700`
- `TC-010701`
- `TC-010702`
- `TC-010703`
- `TC-010704`
- `TC-010705`
- `TC-010706`
- `TC-010707`
- `TC-010708`
- `TC-010709`
- `TC-010710`
- `TC-010711`
- `TC-010712`
- `TC-010713`
- `TC-010714`
- `TC-010715`

## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
