# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-623518b4b3` · Filter `full-atl105` · Selection `{"network": ["PULSE"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T12:16:34.110100+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T12:16:35.611501+00:00

## 1. Summary

| Metric | Value |
| --- | --- |
| Total business requirements | 1 |
| Requirements with ≥ 1 scenario | 1 |
| Requirements with ≥ 1 test case | 1 |
| Requirements fully traced to test data | 0 |
| Requirements not applicable (output-only element) | 0 |
| Requirement coverage | 100.0% |
| Full-chain coverage | 0.0% |
| Total scenarios / test cases | 75 / 188 |
| Orphan scenarios / test cases | 0 / 0 |
| Response-side scenarios linked | 0 |
| Requirements traced via response-side chain only | 0 |

## 2. How to read this document

Section 5 has one entry per business requirement, walking Requirement -> Scenario -> Test Case -> Test Data in order. Each scenario carries its own `chain_side`: `request` is a scenario composed into its own sendable test case as usual; `response` is a scenario about a RESPONSE message (e.g. a field/business rule on 'X Response') that can never be composed into its own test case, instead linked to the REQUEST test case(s) that actually expect that response (test_generation/response_side_mapper.py). `trace_status` combines both chains for a requirement: `FULLY_TRACED` means concrete test data was resolved on disk via EITHER chain; `TEST_CASE_NO_DATA`, `SCENARIO_ONLY` and `REQUIREMENT_ONLY` name the first missing link; `BROKEN_LINK` means a downstream artifact points at an ID that no longer exists upstream. Section 3 lists only the gaps; section 4 is the flat row-per-leaf view for spreadsheet use, carrying its own `Chain` column.

## 3. Coverage gaps (requirements not fully traced)

| Requirement | Segment | Status | Gap reason | Suggested action | Source page |
| --- | --- | --- | --- | --- | --- |
| BR-B53C14E0 | UNMAPPED | TEST_CASE_NO_DATA | Test cases exist but no test data file resolves on disk. | Re-run Test Case Generation to regenerate test data files. | 106 |

## 4. Full matrix

| Requirement | Statement (truncated) | Scenario | Type | Chain | Test Case | Priority | Verification | Test Data File | Status | Review (BR / Scenario / TC) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004554 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004555 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004556 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004557 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004558 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004559 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004560 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004561 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004562 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004563 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004564 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004565 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004566 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004567 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004568 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004569 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004570 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004571 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004572 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004573 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004574 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004575 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004576 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004577 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004578 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004579 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004580 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004581 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004582 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004443 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004444 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004445 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004446 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004447 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004448 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004449 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004450 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004451 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004452 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004453 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004454 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004455 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004456 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004457 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004458 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004459 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004460 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004461 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004462 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004463 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004464 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004465 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004466 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004467 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004468 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004470 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004471 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004472 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004473 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004632 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004634 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-004635 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004474 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004475 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004476 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004477 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004478 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004479 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004480 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004481 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004482 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004483 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004484 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004485 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004486 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004487 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004488 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004489 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004490 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004491 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004492 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004493 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004494 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004495 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004496 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004497 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004498 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004500 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004501 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004502 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004503 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004631 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-004636 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004583 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004584 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004585 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004586 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004587 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004588 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004589 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004590 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004591 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004592 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004593 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004594 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004595 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004596 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004597 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004598 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004599 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004600 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004601 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004602 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004603 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004604 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004605 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004606 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004607 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004608 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004609 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004610 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-004611 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004504 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004505 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004506 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004507 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004508 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004509 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004510 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004511 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004512 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004513 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004514 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004515 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004516 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004517 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004518 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004519 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004520 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004521 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004522 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004523 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004524 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004525 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004526 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004527 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004528 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004529 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004530 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004532 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004533 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004534 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004535 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004536 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004537 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004538 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004539 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004540 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004541 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004542 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004543 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004544 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004545 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004546 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004547 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004548 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004549 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004550 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004551 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004552 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-004553 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004624 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004625 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-004626 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT | business_scenario | request | TC-004612 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT | business_scenario | request | TC-004613 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT | business_scenario | request | TC-004614 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-004616 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-004617 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-004618 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-004630 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-004633 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK | business_scenario | request | TC-004627 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK | business_scenario | request | TC-004628 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK | business_scenario | request | TC-004629 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE | business_scenario | request | TC-004620 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE | business_scenario | request | TC-004621 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE | business_scenario | request | TC-004623 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-B53C14E0 | BUYPASS ATL105 PULSE PINless POS Debit | TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-B53C14E0 — TEST_CASE_NO_DATA · review `dev_approved`
> BUYPASS ATL105 PULSE PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004554** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004554 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004554 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004555** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004555 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004555 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004556** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004556 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004556 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004557** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004557 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004557 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004558** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004558 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004558 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004559** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004559 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004559 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004560** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004560 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004560 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004561** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004561 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004561 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004562** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004562 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004562 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004563** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004563 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004563 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004564** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004564 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004564 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004565** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004565 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004565 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004566** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004566 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004566 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004567** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004567 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004567 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004568** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004568 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004568 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-004569** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004569 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004569 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-004570** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004570 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004570 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-004571** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004571 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004571 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-004572** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004572 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004572 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-004573** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004573 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004573 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-004574** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004574 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004574 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-004575** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004575 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004575 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-004576** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004576 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004576 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004577** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004577 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004577 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004578** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004578 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004578 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004579** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004579 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004579 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004580** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004580 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004580 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004581** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004581 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004581 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004582** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-004582 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004582 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004443** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004443 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004443 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004444** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004444 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004444 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004445** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004445 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004445 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004446** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004446 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004446 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004447** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004447 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004447 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004448** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004448 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004448 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004449** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004449 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004449 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004450** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004450 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004450 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004451** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004451 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004451 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004452** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004452 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004452 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004453** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004453 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004453 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004454** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004454 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004454 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004455** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004455 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004455 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004456** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004456 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004456 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004457** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004457 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004457 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004458** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004458 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004458 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004459** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004459 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004459 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-004460** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004460 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004460 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-004461** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004461 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-004462** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004462 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004462 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-004463** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004463 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004463 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-004464** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004464 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004464 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-004465** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004465 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004465 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-004466** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004466 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004466 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-004467** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004467 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004467 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004468** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004468 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004468 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004470** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004470 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004470 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004471** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004471 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004471 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004472** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004472 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004472 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004473** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004473 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004473 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004632** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004632 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004632 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004634** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004634 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004634 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004635** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-004635 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004635 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004474** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004474 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004474 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004475** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004475 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004475 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004476** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004476 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004476 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004477** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004477 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004477 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004478** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004478 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004478 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004479** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004479 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004479 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004480** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004480 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004480 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004481** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004481 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004481 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004482** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004482 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004482 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004483** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004483 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004483 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004484** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004484 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004484 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004485** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004485 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004485 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004486** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004486 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004486 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004487** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004487 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004487 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004488** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004488 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004488 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004489** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004489 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004489 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-004490** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004490 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004490 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-004491** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004491 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004491 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-004492** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004492 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004492 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-004493** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004493 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004493 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-004494** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004494 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004494 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-004495** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004495 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004495 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-004496** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004496 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004496 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-004497** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004497 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004497 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004498** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004498 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004498 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004500** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004500 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004500 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004501** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004501 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004501 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004502** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004502 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004502 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004503** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004503 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004503 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004631** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004631 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004631 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004636** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-004636 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004636 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004583** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004583 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004583 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004584** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004584 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004584 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004585** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004585 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004585 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004586** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004586 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004586 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004587** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004587 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004588** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004588 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004589** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004589 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004590** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004590 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004590 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004591** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004591 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004591 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004592** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004592 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004592 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004593** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004593 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004593 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004594** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004594 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004594 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004595** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004595 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004595 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004596** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004596 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004596 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004597** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004597 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004597 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-004598** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004598 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-004599** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004599 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004599 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-004600** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004600 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004600 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-004601** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004601 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004601 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-004602** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004602 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004602 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-004603** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004603 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004603 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-004604** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004604 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004604 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-004605** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004605 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004605 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004606** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004606 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004606 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004607** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004607 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004607 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004608** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004608 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004608 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004609** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004609 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004609 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004610** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004610 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004610 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004611** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback — TC-004611 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004611 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004504** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004504 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004504 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004505** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004505 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004506** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004506 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004506 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004507** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004507 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004507 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004508** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004508 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004508 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004509** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004509 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004509 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004510** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004510 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004510 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004511** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004511 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004511 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004512** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004512 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004512 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004513** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004513 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004513 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004514** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004514 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004514 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004515** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004515 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004515 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004516** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004516 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004516 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004517** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004517 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004517 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004518** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004518 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004518 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004519** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004519 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004519 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004520** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004520 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004520 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004521** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004521 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004521 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-004522** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004522 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004522 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-004523** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004523 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004523 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-004524** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004524 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004524 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-004525** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004525 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004525 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-004526** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004526 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004526 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-004527** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004527 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004527 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-004528** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004528 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004528 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-004529** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004529 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004529 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004530** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004530 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004532** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004532 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004532 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004533** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004533 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004533 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004534** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004534 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004534 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004535** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004535 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004535 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004536** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004536 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004536 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004537** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004537 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004537 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004538** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004538 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004538 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004539** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004539 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004539 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004540** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004540 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004540 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004541** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004541 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004541 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004542** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004542 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004542 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004543** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004543 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004543 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004544** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004544 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004545** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004545 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004545 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004546** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004546 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004546 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004547** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004547 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004547 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004548** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004548 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004548 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004549** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004549 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004549 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004550** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004550 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004550 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004551** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004551 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004551 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004552** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004552 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004552 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004553** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-004553 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004553 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004624** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-004624 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004624 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004625** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-004625 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004625 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-004626** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-004626 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004626 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004612** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contact Chip — TC-004612 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004612 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004613** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contact Chip — TC-004613 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004613 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-004614** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contact Chip — TC-004614 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004614 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004616** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-004616 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004616 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004617** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-004617 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004617 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-004618** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-004618 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004618 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004630** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-004630 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004630 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004633** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-004633 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004633 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004627** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Chip Fallback — TC-004627 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004627 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004628** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Chip Fallback — TC-004628 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004628 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-004629** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Chip Fallback — TC-004629 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004629 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-004620** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Magnetic Stripe — TC-004620 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004620 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-004621** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Magnetic Stripe — TC-004621 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004621 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-004623** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Magnetic Stripe — TC-004623 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-004623 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (void_return, Void of a Merchandise Return): `no file`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-PULSE-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 PULSE PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

**Test cases whose test data file did not resolve:**
- `TC-004443`
- `TC-004444`
- `TC-004445`
- `TC-004446`
- `TC-004447`
- `TC-004448`
- `TC-004449`
- `TC-004450`
- `TC-004451`
- `TC-004452`
- `TC-004453`
- `TC-004454`
- `TC-004455`
- `TC-004456`
- `TC-004457`
- `TC-004458`
- `TC-004459`
- `TC-004460`
- `TC-004461`
- `TC-004462`
- `TC-004463`
- `TC-004464`
- `TC-004465`
- `TC-004466`
- `TC-004467`
- `TC-004468`
- `TC-004470`
- `TC-004471`
- `TC-004472`
- `TC-004473`
- `TC-004474`
- `TC-004475`
- `TC-004476`
- `TC-004477`
- `TC-004478`
- `TC-004479`
- `TC-004480`
- `TC-004481`
- `TC-004482`
- `TC-004483`
- `TC-004484`
- `TC-004485`
- `TC-004486`
- `TC-004487`
- `TC-004488`
- `TC-004489`
- `TC-004490`
- `TC-004491`
- `TC-004492`
- `TC-004493`
- `TC-004494`
- `TC-004495`
- `TC-004496`
- `TC-004497`
- `TC-004498`
- `TC-004500`
- `TC-004501`
- `TC-004502`
- `TC-004503`
- `TC-004504`
- `TC-004505`
- `TC-004506`
- `TC-004507`
- `TC-004508`
- `TC-004509`
- `TC-004510`
- `TC-004511`
- `TC-004512`
- `TC-004513`
- `TC-004514`
- `TC-004515`
- `TC-004516`
- `TC-004517`
- `TC-004518`
- `TC-004519`
- `TC-004520`
- `TC-004521`
- `TC-004522`
- `TC-004523`
- `TC-004524`
- `TC-004525`
- `TC-004526`
- `TC-004527`
- `TC-004528`
- `TC-004529`
- `TC-004530`
- `TC-004532`
- `TC-004533`
- `TC-004534`
- `TC-004535`
- `TC-004536`
- `TC-004537`
- `TC-004538`
- `TC-004539`
- `TC-004540`
- `TC-004541`
- `TC-004542`
- `TC-004543`
- `TC-004544`
- `TC-004545`
- `TC-004546`
- `TC-004547`
- `TC-004548`
- `TC-004549`
- `TC-004550`
- `TC-004551`
- `TC-004552`
- `TC-004553`
- `TC-004554`
- `TC-004555`
- `TC-004556`
- `TC-004557`
- `TC-004558`
- `TC-004559`
- `TC-004560`
- `TC-004561`
- `TC-004562`
- `TC-004563`
- `TC-004564`
- `TC-004565`
- `TC-004566`
- `TC-004567`
- `TC-004568`
- `TC-004569`
- `TC-004570`
- `TC-004571`
- `TC-004572`
- `TC-004573`
- `TC-004574`
- `TC-004575`
- `TC-004576`
- `TC-004577`
- `TC-004578`
- `TC-004579`
- `TC-004580`
- `TC-004581`
- `TC-004582`
- `TC-004583`
- `TC-004584`
- `TC-004585`
- `TC-004586`
- `TC-004587`
- `TC-004588`
- `TC-004589`
- `TC-004590`
- `TC-004591`
- `TC-004592`
- `TC-004593`
- `TC-004594`
- `TC-004595`
- `TC-004596`
- `TC-004597`
- `TC-004598`
- `TC-004599`
- `TC-004600`
- `TC-004601`
- `TC-004602`
- `TC-004603`
- `TC-004604`
- `TC-004605`
- `TC-004606`
- `TC-004607`
- `TC-004608`
- `TC-004609`
- `TC-004610`
- `TC-004611`
- `TC-004612`
- `TC-004613`
- `TC-004614`
- `TC-004616`
- `TC-004617`
- `TC-004618`
- `TC-004620`
- `TC-004621`
- `TC-004623`
- `TC-004624`
- `TC-004625`
- `TC-004626`
- `TC-004627`
- `TC-004628`
- `TC-004629`
- `TC-004630`
- `TC-004631`
- `TC-004632`
- `TC-004633`
- `TC-004634`
- `TC-004635`
- `TC-004636`

## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
