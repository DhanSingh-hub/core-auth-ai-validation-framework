# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-e48c551418` · Filter `full-atl105` · Selection `{"network": ["JEANIE_DIRECT"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T15:45:43.285423+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T15:45:44.610356+00:00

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
| BR-01485B72 | UNMAPPED | TEST_CASE_NO_DATA | Test cases exist but no test data file resolves on disk. | Re-run Test Case Generation to regenerate test data files. | 106 |

## 4. Full matrix

| Requirement | Statement (truncated) | Scenario | Type | Chain | Test Case | Priority | Verification | Test Data File | Status | Review (BR / Scenario / TC) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026283 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026284 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026285 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026286 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026287 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026288 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026289 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026290 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026291 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026292 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026293 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026294 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026295 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026296 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026297 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026298 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026299 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026300 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026301 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026302 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026303 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026304 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026305 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026306 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026307 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026308 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026309 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026310 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026321 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026245 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026246 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026247 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026248 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026249 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026250 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026251 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026252 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026253 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026254 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026255 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026256 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026257 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026258 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026259 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026260 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026261 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026262 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026263 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026264 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026265 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026266 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026267 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026268 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026269 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026270 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026271 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026273 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026274 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026275 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026276 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026277 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026278 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026279 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026280 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026281 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026282 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026319 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026320 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026315 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026316 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026317 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-026311 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-026312 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-026314 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-026318 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-01485B72 | BUYPASS ATL105 Jeanie Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-01485B72 — TEST_CASE_NO_DATA · review `dev_approved`
> BUYPASS ATL105 Jeanie Direct PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026283** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026283 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026283 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026284** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026284 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026284 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026285** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026285 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026285 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026286** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026286 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026286 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026287** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026287 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026287 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026288** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026288 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026288 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026289** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026289 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026289 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026290** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026290 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026290 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026291** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026291 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026291 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026292** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026292 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026292 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026293** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026293 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026293 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026294** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026294 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026294 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026295** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026295 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026295 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026296** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026296 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026296 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026297** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026297 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026297 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-026298** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026298 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026298 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-026299** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026299 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026299 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-026300** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026300 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026300 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-026301** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026301 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026301 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-026302** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026302 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026302 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-026303** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026303 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026303 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-026304** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026304 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026304 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-026305** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026305 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026305 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026306** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026306 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026306 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026307** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026307 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026307 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026308** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026308 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026308 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026309** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026309 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026309 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026310** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026310 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026310 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026321** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026321 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026321 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026245** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026245 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026245 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026246** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026246 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026246 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026247** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026247 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026247 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026248** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026248 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026248 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026249** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026249 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026249 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026250** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026250 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026250 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026251** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026251 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026251 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026252** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026252 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026252 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026253** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026253 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026253 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026254** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026254 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026254 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026255** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026255 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026255 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026256** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026256 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026256 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026257** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026257 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026257 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026258** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026258 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026258 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026259** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026259 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026259 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026260** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026260 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026260 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026261** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026261 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026261 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026262** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026262 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026262 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-026263** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026263 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026263 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-026264** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026264 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026264 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-026265** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026265 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026265 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-026266** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026266 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026266 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-026267** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026267 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026267 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-026268** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026268 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026268 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-026269** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026269 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026269 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-026270** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026270 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026270 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026271** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026271 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026271 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026273** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026273 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026273 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026274** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026274 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026274 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026275** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026275 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026275 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026276** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026276 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026276 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026277** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026277 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026277 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026278** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026278 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026278 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026279** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026279 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026279 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026280** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026280 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026280 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026281** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026281 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026281 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026282** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026282 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026282 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026319** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026319 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026319 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026320** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-026320 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026320 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026315** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-026315 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026315 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026316** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-026316 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026316 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-026317** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-026317 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026317 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026311** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-026311 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026311 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-026312** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-026312 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026312 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-026314** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-026314 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026314 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (void_return, Void of a Merchandise Return): `no file`
  - **TC-026318** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-026318 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-026318 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Jeanie Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

**Test cases whose test data file did not resolve:**
- `TC-026245`
- `TC-026246`
- `TC-026247`
- `TC-026248`
- `TC-026249`
- `TC-026250`
- `TC-026251`
- `TC-026252`
- `TC-026253`
- `TC-026254`
- `TC-026255`
- `TC-026256`
- `TC-026257`
- `TC-026258`
- `TC-026259`
- `TC-026260`
- `TC-026261`
- `TC-026262`
- `TC-026263`
- `TC-026264`
- `TC-026265`
- `TC-026266`
- `TC-026267`
- `TC-026268`
- `TC-026269`
- `TC-026270`
- `TC-026271`
- `TC-026273`
- `TC-026274`
- `TC-026275`
- `TC-026276`
- `TC-026277`
- `TC-026278`
- `TC-026279`
- `TC-026280`
- `TC-026281`
- `TC-026282`
- `TC-026283`
- `TC-026284`
- `TC-026285`
- `TC-026286`
- `TC-026287`
- `TC-026288`
- `TC-026289`
- `TC-026290`
- `TC-026291`
- `TC-026292`
- `TC-026293`
- `TC-026294`
- `TC-026295`
- `TC-026296`
- `TC-026297`
- `TC-026298`
- `TC-026299`
- `TC-026300`
- `TC-026301`
- `TC-026302`
- `TC-026303`
- `TC-026304`
- `TC-026305`
- `TC-026306`
- `TC-026307`
- `TC-026308`
- `TC-026309`
- `TC-026310`
- `TC-026311`
- `TC-026312`
- `TC-026314`
- `TC-026315`
- `TC-026316`
- `TC-026317`
- `TC-026318`
- `TC-026319`
- `TC-026320`
- `TC-026321`

## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
