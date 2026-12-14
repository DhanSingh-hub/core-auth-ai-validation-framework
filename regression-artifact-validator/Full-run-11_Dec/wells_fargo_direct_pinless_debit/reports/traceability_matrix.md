# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-0b4844940d` · Filter `full-atl105` · Selection `{"network": ["WELLS_FARGO_DIRECT"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T14:16:55.153219+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T14:16:56.535511+00:00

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
| BR-88556253 | UNMAPPED | TEST_CASE_NO_DATA | Test cases exist but no test data file resolves on disk. | Re-run Test Case Generation to regenerate test data files. | 106 |

## 4. Full matrix

| Requirement | Statement (truncated) | Scenario | Type | Chain | Test Case | Priority | Verification | Test Data File | Status | Review (BR / Scenario / TC) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015256 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015257 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015258 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015259 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015260 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015261 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015262 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015263 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015264 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015265 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015266 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015267 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015268 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015269 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015270 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015271 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015272 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015273 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015274 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015275 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015276 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015277 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015278 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015279 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015280 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015281 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015282 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015283 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015294 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015218 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015219 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015220 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015221 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015222 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015223 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015224 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015225 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015226 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015227 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015228 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015229 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015230 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015231 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015232 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015233 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015234 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015235 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015236 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015237 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015238 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015239 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015240 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015241 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015242 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015243 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015244 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015246 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015247 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015248 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015249 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015250 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015251 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015252 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015253 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015254 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015255 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015292 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015293 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015288 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015289 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015290 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-015284 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-015285 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-015287 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-015291 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-88556253 | BUYPASS ATL105 Wells Fargo Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-88556253 — TEST_CASE_NO_DATA · review `dev_approved`
> BUYPASS ATL105 Wells Fargo Direct PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015256** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015256 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015256 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015257** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015257 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015257 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015258** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015258 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015258 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015259** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015259 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015259 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015260** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015260 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015260 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015261** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015261 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015261 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015262** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015262 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015262 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015263** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015263 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015263 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015264** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015264 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015264 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015265** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015265 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015265 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015266** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015266 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015266 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015267** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015267 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015267 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015268** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015268 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015268 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015269** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015269 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015269 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015270** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015270 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015270 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-015271** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015271 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015271 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-015272** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015272 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015272 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-015273** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015273 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015273 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-015274** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015274 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015274 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-015275** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015275 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015275 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-015276** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015276 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015276 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-015277** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015277 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015277 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-015278** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015278 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015278 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015279** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015279 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015279 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015280** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015280 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015280 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015281** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015281 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015281 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015282** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015282 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015282 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015283** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015283 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015283 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015294** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015294 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015294 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015218** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015218 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015218 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015219** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015219 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015219 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015220** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015220 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015220 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015221** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015221 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015221 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015222** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015222 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015222 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015223** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015223 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015223 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015224** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015224 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015224 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015225** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015225 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015225 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015226** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015226 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015226 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015227** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015227 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015227 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015228** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015228 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015228 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015229** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015229 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015229 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015230** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015230 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015230 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015231** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015231 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015231 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015232** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015232 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015232 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015233** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015233 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015233 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015234** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015234 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015234 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015235** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015235 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015235 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-015236** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015236 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015236 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-015237** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015237 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015237 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-015238** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015238 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015238 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-015239** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015239 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015239 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-015240** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015240 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015240 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-015241** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015241 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015241 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-015242** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015242 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015242 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-015243** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015243 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015243 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015244** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015244 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015244 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015246** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015246 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015246 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015247** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015247 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015247 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015248** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015248 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015248 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015249** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015249 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015249 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015250** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015250 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015250 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015251** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015251 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015251 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015252** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015252 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015252 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015253** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015253 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015253 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015254** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015254 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015254 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015255** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015255 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015255 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015292** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015292 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015292 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015293** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-015293 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015293 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015288** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-015288 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015288 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015289** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-015289 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015289 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-015290** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-015290 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015290 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015284** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-015284 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015284 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-015285** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-015285 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015285 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-015287** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-015287 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015287 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (void_return, Void of a Merchandise Return): `no file`
  - **TC-015291** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-015291 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-015291 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_DIRECT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

**Test cases whose test data file did not resolve:**
- `TC-015218`
- `TC-015219`
- `TC-015220`
- `TC-015221`
- `TC-015222`
- `TC-015223`
- `TC-015224`
- `TC-015225`
- `TC-015226`
- `TC-015227`
- `TC-015228`
- `TC-015229`
- `TC-015230`
- `TC-015231`
- `TC-015232`
- `TC-015233`
- `TC-015234`
- `TC-015235`
- `TC-015236`
- `TC-015237`
- `TC-015238`
- `TC-015239`
- `TC-015240`
- `TC-015241`
- `TC-015242`
- `TC-015243`
- `TC-015244`
- `TC-015246`
- `TC-015247`
- `TC-015248`
- `TC-015249`
- `TC-015250`
- `TC-015251`
- `TC-015252`
- `TC-015253`
- `TC-015254`
- `TC-015255`
- `TC-015256`
- `TC-015257`
- `TC-015258`
- `TC-015259`
- `TC-015260`
- `TC-015261`
- `TC-015262`
- `TC-015263`
- `TC-015264`
- `TC-015265`
- `TC-015266`
- `TC-015267`
- `TC-015268`
- `TC-015269`
- `TC-015270`
- `TC-015271`
- `TC-015272`
- `TC-015273`
- `TC-015274`
- `TC-015275`
- `TC-015276`
- `TC-015277`
- `TC-015278`
- `TC-015279`
- `TC-015280`
- `TC-015281`
- `TC-015282`
- `TC-015283`
- `TC-015284`
- `TC-015285`
- `TC-015287`
- `TC-015288`
- `TC-015289`
- `TC-015290`
- `TC-015291`
- `TC-015292`
- `TC-015293`
- `TC-015294`

## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
