# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-f90e756a49` · Filter `full-atl105` · Selection `{"network": ["WELLS_FARGO_PAYPOINT"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T13:23:11.902836+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T13:23:13.125444+00:00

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
| BR-E35E1087 | UNMAPPED | TEST_CASE_NO_DATA | Test cases exist but no test data file resolves on disk. | Re-run Test Case Generation to regenerate test data files. | 106 |

## 4. Full matrix

| Requirement | Statement (truncated) | Scenario | Type | Chain | Test Case | Priority | Verification | Test Data File | Status | Review (BR / Scenario / TC) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014371 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014372 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014373 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014374 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014375 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014376 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014377 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014378 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014379 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014380 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014381 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014382 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014383 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014384 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014385 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014386 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014387 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014388 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014389 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014390 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014391 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014392 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014393 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014394 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014395 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014396 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014397 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014398 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014409 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014333 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014334 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014335 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014336 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014337 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014338 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014339 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014340 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014341 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014342 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014343 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014344 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014345 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014346 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014347 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014348 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014349 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014350 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014351 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014352 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014353 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014354 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014355 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014356 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014357 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014358 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014359 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014361 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014362 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014363 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014364 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014365 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014366 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014367 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014368 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014369 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014370 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014407 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014408 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014403 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014404 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014405 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-014399 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-014400 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-014402 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-014406 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-E35E1087 — TEST_CASE_NO_DATA · review `dev_approved`
> BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014371** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014371 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014371 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014372** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014372 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014372 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014373** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014373 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014373 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014374** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014374 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014374 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014375** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014375 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014375 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014376** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014376 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014376 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014377** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014377 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014377 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014378** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014378 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014378 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014379** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014379 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014379 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014380** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014380 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014380 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014381** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014381 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014381 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014382** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014382 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014382 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014383** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014383 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014383 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014384** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014384 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014384 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014385** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014385 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014385 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014386** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014386 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014386 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014387** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014387 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014387 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-014388** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014388 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014388 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-014389** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014389 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014389 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014390** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014390 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014390 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014391** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014391 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014391 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-014392** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014392 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014392 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-014393** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014393 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014393 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014394** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014394 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014394 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014395** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014395 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014395 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014396** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014396 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014396 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014397** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014397 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014397 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014398** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014398 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014398 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014409** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014409 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014409 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014333** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014333 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014333 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014334** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014334 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014334 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014335** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014335 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014335 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014336** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014336 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014336 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014337** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014337 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014337 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014338** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014338 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014338 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014339** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014339 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014339 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014340** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014340 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014340 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014341** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014341 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014341 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014342** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014342 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014342 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014343** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014343 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014343 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014344** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014344 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014344 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014345** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014345 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014345 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014346** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014346 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014346 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014347** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014347 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014347 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014348** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014348 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014348 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014349** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014349 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014349 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014350** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014350 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014350 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014351** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014351 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014351 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014352** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014352 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014352 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-014353** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014353 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014353 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-014354** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014354 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014354 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014355** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014355 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014355 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-014356** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014356 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014356 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-014357** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014357 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014357 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-014358** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014358 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014358 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014359** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014359 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014359 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014361** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014361 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014361 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014362** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014362 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014362 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014363** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014363 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014363 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014364** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014364 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014364 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014365** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014365 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014365 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014366** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014366 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014366 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014367** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014367 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014367 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014368** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014368 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014368 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014369** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014369 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014369 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014370** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014370 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014370 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014407** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014407 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014407 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014408** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-014408 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014408 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014403** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-014403 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014403 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014404** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-014404 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014404 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-014405** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-014405 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014405 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014399** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe — TC-014399 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014399 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-014400** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe — TC-014400 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014400 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-014402** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe — TC-014402 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014402 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (void_return, Void of a Merchandise Return): `no file`
  - **TC-014406** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe — TC-014406 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-014406 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

**Test cases whose test data file did not resolve:**
- `TC-014333`
- `TC-014334`
- `TC-014335`
- `TC-014336`
- `TC-014337`
- `TC-014338`
- `TC-014339`
- `TC-014340`
- `TC-014341`
- `TC-014342`
- `TC-014343`
- `TC-014344`
- `TC-014345`
- `TC-014346`
- `TC-014347`
- `TC-014348`
- `TC-014349`
- `TC-014350`
- `TC-014351`
- `TC-014352`
- `TC-014353`
- `TC-014354`
- `TC-014355`
- `TC-014356`
- `TC-014357`
- `TC-014358`
- `TC-014359`
- `TC-014361`
- `TC-014362`
- `TC-014363`
- `TC-014364`
- `TC-014365`
- `TC-014366`
- `TC-014367`
- `TC-014368`
- `TC-014369`
- `TC-014370`
- `TC-014371`
- `TC-014372`
- `TC-014373`
- `TC-014374`
- `TC-014375`
- `TC-014376`
- `TC-014377`
- `TC-014378`
- `TC-014379`
- `TC-014380`
- `TC-014381`
- `TC-014382`
- `TC-014383`
- `TC-014384`
- `TC-014385`
- `TC-014386`
- `TC-014387`
- `TC-014388`
- `TC-014389`
- `TC-014390`
- `TC-014391`
- `TC-014392`
- `TC-014393`
- `TC-014394`
- `TC-014395`
- `TC-014396`
- `TC-014397`
- `TC-014398`
- `TC-014399`
- `TC-014400`
- `TC-014402`
- `TC-014403`
- `TC-014404`
- `TC-014405`
- `TC-014406`
- `TC-014407`
- `TC-014408`
- `TC-014409`

## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
