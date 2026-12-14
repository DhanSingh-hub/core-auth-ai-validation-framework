# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-f6c5b885fd` · Filter `full-atl105` · Selection `{"network": ["OPTIS_OMAHA_CYCLE"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T15:33:12.607948+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T15:33:13.763504+00:00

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
| Total scenarios / test cases | 30 / 75 |
| Orphan scenarios / test cases | 0 / 0 |
| Response-side scenarios linked | 0 |
| Requirements traced via response-side chain only | 0 |

## 2. How to read this document

Section 5 has one entry per business requirement, walking Requirement -> Scenario -> Test Case -> Test Data in order. Each scenario carries its own `chain_side`: `request` is a scenario composed into its own sendable test case as usual; `response` is a scenario about a RESPONSE message (e.g. a field/business rule on 'X Response') that can never be composed into its own test case, instead linked to the REQUEST test case(s) that actually expect that response (test_generation/response_side_mapper.py). `trace_status` combines both chains for a requirement: `FULLY_TRACED` means concrete test data was resolved on disk via EITHER chain; `TEST_CASE_NO_DATA`, `SCENARIO_ONLY` and `REQUIREMENT_ONLY` name the first missing link; `BROKEN_LINK` means a downstream artifact points at an ID that no longer exists upstream. Section 3 lists only the gaps; section 4 is the flat row-per-leaf view for spreadsheet use, carrying its own `Chain` column.

## 3. Coverage gaps (requirements not fully traced)

| Requirement | Segment | Status | Gap reason | Suggested action | Source page |
| --- | --- | --- | --- | --- | --- |
| BR-8D19C54B | UNMAPPED | TEST_CASE_NO_DATA | Test cases exist but no test data file resolves on disk. | Re-run Test Case Generation to regenerate test data files. | 106 |

## 4. Full matrix

| Requirement | Statement (truncated) | Scenario | Type | Chain | Test Case | Priority | Verification | Test Data File | Status | Review (BR / Scenario / TC) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024419 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024420 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024421 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024422 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024423 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024424 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024425 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024426 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024427 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024428 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024429 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024430 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024431 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024432 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024433 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024434 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024435 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024436 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024437 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024438 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024439 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024440 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024441 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024442 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024443 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024444 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024445 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024446 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024457 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024381 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024382 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024383 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024384 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024385 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024386 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024387 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024388 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024389 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024390 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024391 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024392 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024393 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024394 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024395 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024396 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024397 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024398 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024399 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024400 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024401 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024402 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024403 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024404 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024405 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024406 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024407 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024409 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024410 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024411 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024412 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024413 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024414 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024415 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024416 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024417 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024418 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024455 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024456 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024451 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024452 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024453 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE | business_scenario | request | TC-024447 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE | business_scenario | request | TC-024448 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE | business_scenario | request | TC-024450 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE | business_scenario | request | TC-024454 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-8D19C54B | BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit | TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-8D19C54B — TEST_CASE_NO_DATA · review `dev_approved`
> BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024419** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024419 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024419 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024420** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024420 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024420 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024421** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024421 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024422** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024422 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024422 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024423** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024423 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024423 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024424** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024424 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024424 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024425** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024425 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024425 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024426** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024426 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024426 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024427** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024427 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024427 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024428** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024428 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024428 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024429** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024429 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024429 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024430** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024430 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024430 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024431** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024431 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024431 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024432** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024432 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024432 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024433** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024433 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024433 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-024434** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024434 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024434 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-024435** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024435 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024435 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-024436** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024436 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024436 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-024437** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024437 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024437 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-024438** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024438 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024438 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-024439** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024439 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024439 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-024440** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024440 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024440 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-024441** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024441 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024441 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024442** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024442 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024442 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024443** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024443 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024443 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024444** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024444 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024444 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024445** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024445 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024445 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024446** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024446 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024446 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024457** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024457 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024457 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024381** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024381 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024381 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024382** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024382 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024382 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024383** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024383 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024383 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024384** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024384 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024384 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024385** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024385 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024385 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024386** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024386 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024386 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024387** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024387 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024387 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024388** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024388 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024388 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024389** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024389 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024389 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024390** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024390 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024390 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024391** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024391 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024391 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024392** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024392 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024392 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024393** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024393 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024393 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024394** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024394 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024394 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024395** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024395 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024395 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024396** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024396 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024396 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024397** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024397 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024397 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024398** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024398 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024398 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-024399** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024399 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024399 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-024400** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024400 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024400 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-024401** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024401 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024401 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-024402** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024402 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024402 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-024403** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024403 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024403 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-024404** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024404 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024404 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-024405** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024405 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024405 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-024406** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024406 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024406 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024407** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024407 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024407 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024409** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024409 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024409 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024410** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024410 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024410 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024411** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024411 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024411 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024412** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024412 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024412 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024413** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024413 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024413 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024414** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024414 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024414 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024415** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024415 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024415 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024416** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024416 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024416 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024417** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024417 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024417 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024418** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024418 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024418 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024455** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024455 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024455 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024456** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-024456 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024456 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024451** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-024451 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024451 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024452** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-024452 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024452 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-024453** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-024453 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024453 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024447** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Magnetic Stripe — TC-024447 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024447 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-024448** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Magnetic Stripe — TC-024448 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024448 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-024450** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Magnetic Stripe — TC-024450 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024450 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (void_return, Void of a Merchandise Return): `no file`
  - **TC-024454** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Magnetic Stripe — TC-024454 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-024454 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

**Test cases whose test data file did not resolve:**
- `TC-024381`
- `TC-024382`
- `TC-024383`
- `TC-024384`
- `TC-024385`
- `TC-024386`
- `TC-024387`
- `TC-024388`
- `TC-024389`
- `TC-024390`
- `TC-024391`
- `TC-024392`
- `TC-024393`
- `TC-024394`
- `TC-024395`
- `TC-024396`
- `TC-024397`
- `TC-024398`
- `TC-024399`
- `TC-024400`
- `TC-024401`
- `TC-024402`
- `TC-024403`
- `TC-024404`
- `TC-024405`
- `TC-024406`
- `TC-024407`
- `TC-024409`
- `TC-024410`
- `TC-024411`
- `TC-024412`
- `TC-024413`
- `TC-024414`
- `TC-024415`
- `TC-024416`
- `TC-024417`
- `TC-024418`
- `TC-024419`
- `TC-024420`
- `TC-024421`
- `TC-024422`
- `TC-024423`
- `TC-024424`
- `TC-024425`
- `TC-024426`
- `TC-024427`
- `TC-024428`
- `TC-024429`
- `TC-024430`
- `TC-024431`
- `TC-024432`
- `TC-024433`
- `TC-024434`
- `TC-024435`
- `TC-024436`
- `TC-024437`
- `TC-024438`
- `TC-024439`
- `TC-024440`
- `TC-024441`
- `TC-024442`
- `TC-024443`
- `TC-024444`
- `TC-024445`
- `TC-024446`
- `TC-024447`
- `TC-024448`
- `TC-024450`
- `TC-024451`
- `TC-024452`
- `TC-024453`
- `TC-024454`
- `TC-024455`
- `TC-024456`
- `TC-024457`

## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
