# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-89f90a09b4` · Filter `full-atl105` · Selection `{"network": ["STAR"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T12:21:34.326811+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T12:21:36.096148+00:00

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
| Total scenarios / test cases | 75 / 177 |
| Orphan scenarios / test cases | 0 / 0 |
| Response-side scenarios linked | 0 |
| Requirements traced via response-side chain only | 0 |

## 2. How to read this document

Section 5 has one entry per business requirement, walking Requirement -> Scenario -> Test Case -> Test Data in order. Each scenario carries its own `chain_side`: `request` is a scenario composed into its own sendable test case as usual; `response` is a scenario about a RESPONSE message (e.g. a field/business rule on 'X Response') that can never be composed into its own test case, instead linked to the REQUEST test case(s) that actually expect that response (test_generation/response_side_mapper.py). `trace_status` combines both chains for a requirement: `FULLY_TRACED` means concrete test data was resolved on disk via EITHER chain; `TEST_CASE_NO_DATA`, `SCENARIO_ONLY` and `REQUIREMENT_ONLY` name the first missing link; `BROKEN_LINK` means a downstream artifact points at an ID that no longer exists upstream. Section 3 lists only the gaps; section 4 is the flat row-per-leaf view for spreadsheet use, carrying its own `Chain` column.

## 3. Coverage gaps (requirements not fully traced)

| Requirement | Segment | Status | Gap reason | Suggested action | Source page |
| --- | --- | --- | --- | --- | --- |
| BR-DC060729 | UNMAPPED | TEST_CASE_NO_DATA | Test cases exist but no test data file resolves on disk. | Re-run Test Case Generation to regenerate test data files. | 106 |

## 4. Full matrix

| Requirement | Statement (truncated) | Scenario | Type | Chain | Test Case | Priority | Verification | Test Data File | Status | Review (BR / Scenario / TC) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005229 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005230 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005231 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005232 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005233 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005234 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005235 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005236 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005237 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005238 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005239 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005240 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005241 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005242 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005243 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005244 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005245 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005246 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005247 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005248 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005249 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005250 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005251 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005252 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005253 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005254 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005255 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005256 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005257 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005129 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005130 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005131 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005132 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005133 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005134 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005135 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005136 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005137 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005138 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005139 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005140 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005141 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005142 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005143 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005144 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005145 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005146 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005147 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005148 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005149 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005150 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005151 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005152 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005153 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005154 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005156 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005157 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005158 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005159 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005307 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005309 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005310 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005160 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005161 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005162 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005163 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005164 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005165 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005166 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005167 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005168 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005169 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005170 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005171 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005172 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005173 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005174 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005175 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005176 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005177 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005178 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005179 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005180 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005181 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005182 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005183 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005184 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005186 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005187 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005188 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005189 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005306 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005311 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005258 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005259 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005260 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005261 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005262 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005263 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005264 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005265 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005266 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005267 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005268 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005269 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005270 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005271 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005272 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005273 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005274 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005275 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005276 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005277 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005278 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005279 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005280 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005281 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005282 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005283 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005284 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005285 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005286 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005190 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005191 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005192 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005193 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005194 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005195 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005196 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005197 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005198 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005199 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005200 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005201 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005202 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005203 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005204 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005205 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005206 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005207 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005208 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005209 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005210 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005211 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005212 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005213 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005214 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005215 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005216 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005218 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005219 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005220 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005221 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005222 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005223 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005224 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005225 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005226 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005227 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005228 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005299 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005300 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005301 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT | business_scenario | request | TC-005287 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT | business_scenario | request | TC-005288 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT | business_scenario | request | TC-005289 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-005291 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-005292 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-005293 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-005305 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-005308 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK | business_scenario | request | TC-005302 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK | business_scenario | request | TC-005303 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK | business_scenario | request | TC-005304 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE | business_scenario | request | TC-005295 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE | business_scenario | request | TC-005296 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE | business_scenario | request | TC-005298 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-DC060729 | BUYPASS ATL105 STAR PINless POS Debit | TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-DC060729 — TEST_CASE_NO_DATA · review `dev_approved`
> BUYPASS ATL105 STAR PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005229** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005229 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005229 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005230** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005230 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005230 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005231** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005231 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005231 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005232** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005232 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005232 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005233** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005233 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005233 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005234** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005234 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005234 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005235** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005235 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005235 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005236** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005236 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005236 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005237** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005237 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005237 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005238** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005238 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005238 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005239** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005239 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005239 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005240** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005240 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005240 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005241** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005241 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005241 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005242** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005242 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005242 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005243** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005243 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005243 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-005244** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005244 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005244 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-005245** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005245 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005245 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-005246** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005246 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005246 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-005247** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005247 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005247 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-005248** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005248 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005248 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-005249** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005249 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005249 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-005250** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005250 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005250 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-005251** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005251 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005251 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005252** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005252 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005252 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005253** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005253 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005253 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005254** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005254 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005254 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005255** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005255 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005255 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005256** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005256 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005256 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005257** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-005257 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005257 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005129** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005129 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005129 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005130** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005130 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005130 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005131** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005131 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005131 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005132** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005132 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005132 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005133** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005133 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005133 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005134** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005134 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005134 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005135** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005135 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005135 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005136** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005136 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005136 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005137** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005137 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005137 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005138** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005138 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005138 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005139** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005139 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005139 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005140** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005140 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005140 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005141** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005141 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005141 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005142** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005142 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005142 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005143** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005143 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005143 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005144** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005144 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005144 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005145** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005145 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005145 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-005146** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005146 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005146 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-005147** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005147 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005147 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-005148** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005148 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005148 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-005149** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005149 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005149 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-005150** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005150 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005150 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-005151** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005151 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005151 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-005152** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005152 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005152 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-005153** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005153 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005153 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005154** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005154 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005154 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005156** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005156 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005156 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005157** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005157 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005157 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005158** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005158 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005158 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005159** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005159 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005159 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005307** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005307 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005307 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005309** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005309 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005309 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005310** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-005310 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005310 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005160** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005160 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005160 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005161** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005161 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005161 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005162** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005162 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005162 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005163** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005163 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005163 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005164** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005164 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005164 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005165** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005165 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005165 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005166** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005166 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005166 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005167** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005167 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005167 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005168** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005168 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005168 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005169** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005169 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005169 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005170** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005170 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005170 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005171** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005171 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005171 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005172** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005172 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005172 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005173** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005173 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005173 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005174** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005174 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005174 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005175** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005175 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005175 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-005176** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005176 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005176 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-005177** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005177 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005177 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-005178** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005178 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005178 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-005179** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005179 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005179 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-005180** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005180 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005180 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-005181** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005181 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005181 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-005182** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005182 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005182 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-005183** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005183 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005183 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005184** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005184 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005184 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005186** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005186 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005186 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005187** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005187 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005187 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005188** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005188 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005188 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005189** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005189 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005189 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005306** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005306 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005306 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005311** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-005311 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005311 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005258** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005258 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005258 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005259** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005259 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005259 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005260** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005260 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005260 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005261** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005261 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005261 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005262** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005262 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005262 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005263** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005263 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005263 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005264** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005264 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005264 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005265** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005265 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005265 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005266** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005266 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005266 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005267** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005267 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005267 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005268** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005268 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005268 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005269** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005269 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005269 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005270** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005270 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005270 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005271** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005271 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005271 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005272** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005272 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005272 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-005273** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005273 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005273 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-005274** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005274 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005274 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-005275** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005275 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005275 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-005276** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005276 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005276 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-005277** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005277 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005277 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-005278** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005278 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005278 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-005279** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005279 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005279 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-005280** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005280 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005280 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005281** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005281 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005281 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005282** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005282 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005282 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005283** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005283 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005283 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005284** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005284 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005284 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005285** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005285 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005285 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005286** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback — TC-005286 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005286 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005190** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005190 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005190 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005191** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005191 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005191 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005192** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005192 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005192 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005193** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005193 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005193 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005194** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005194 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005194 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005195** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005195 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005195 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005196** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005196 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005196 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005197** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005197 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005197 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005198** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005198 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005198 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005199** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005199 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005199 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005200** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005200 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005200 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005201** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005201 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005201 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005202** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005202 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005202 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005203** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005203 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005203 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005204** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005204 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005204 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005205** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005205 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005205 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005206** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005206 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005206 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005207** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005207 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005207 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-005208** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005208 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005208 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-005209** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005209 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005209 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-005210** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005210 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005210 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-005211** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005211 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005211 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-005212** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005212 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005212 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-005213** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005213 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005213 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-005214** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005214 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005214 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-005215** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005215 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005215 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005216** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005216 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005216 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005218** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005218 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005218 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005219** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005219 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005219 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005220** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005220 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005220 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005221** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005221 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005221 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005222** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005222 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005222 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005223** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005223 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005223 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005224** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005224 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005224 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005225** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005225 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005225 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005226** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005226 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005226 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005227** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005227 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005227 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005228** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-005228 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005228 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005299** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-005299 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005299 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005300** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-005300 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005300 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-005301** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-005301 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005301 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005287** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contact Chip — TC-005287 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005287 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005288** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contact Chip — TC-005288 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005288 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-005289** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contact Chip — TC-005289 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005289 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005291** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-005291 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005291 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005292** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-005292 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005292 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-005293** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-005293 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005293 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005305** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-005305 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005305 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005308** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-005308 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005308 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005302** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Chip Fallback — TC-005302 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005302 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005303** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Chip Fallback — TC-005303 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005303 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-005304** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Chip Fallback — TC-005304 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005304 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005295** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Magnetic Stripe — TC-005295 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005295 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-005296** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Magnetic Stripe — TC-005296 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005296 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-005298** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Magnetic Stripe — TC-005298 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-005298 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (void_return, Void of a Merchandise Return): `no file`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-STAR-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 STAR PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

**Test cases whose test data file did not resolve:**
- `TC-005129`
- `TC-005130`
- `TC-005131`
- `TC-005132`
- `TC-005133`
- `TC-005134`
- `TC-005135`
- `TC-005136`
- `TC-005137`
- `TC-005138`
- `TC-005139`
- `TC-005140`
- `TC-005141`
- `TC-005142`
- `TC-005143`
- `TC-005144`
- `TC-005145`
- `TC-005146`
- `TC-005147`
- `TC-005148`
- `TC-005149`
- `TC-005150`
- `TC-005151`
- `TC-005152`
- `TC-005153`
- `TC-005154`
- `TC-005156`
- `TC-005157`
- `TC-005158`
- `TC-005159`
- `TC-005160`
- `TC-005161`
- `TC-005162`
- `TC-005163`
- `TC-005164`
- `TC-005165`
- `TC-005166`
- `TC-005167`
- `TC-005168`
- `TC-005169`
- `TC-005170`
- `TC-005171`
- `TC-005172`
- `TC-005173`
- `TC-005174`
- `TC-005175`
- `TC-005176`
- `TC-005177`
- `TC-005178`
- `TC-005179`
- `TC-005180`
- `TC-005181`
- `TC-005182`
- `TC-005183`
- `TC-005184`
- `TC-005186`
- `TC-005187`
- `TC-005188`
- `TC-005189`
- `TC-005190`
- `TC-005191`
- `TC-005192`
- `TC-005193`
- `TC-005194`
- `TC-005195`
- `TC-005196`
- `TC-005197`
- `TC-005198`
- `TC-005199`
- `TC-005200`
- `TC-005201`
- `TC-005202`
- `TC-005203`
- `TC-005204`
- `TC-005205`
- `TC-005206`
- `TC-005207`
- `TC-005208`
- `TC-005209`
- `TC-005210`
- `TC-005211`
- `TC-005212`
- `TC-005213`
- `TC-005214`
- `TC-005215`
- `TC-005216`
- `TC-005218`
- `TC-005219`
- `TC-005220`
- `TC-005221`
- `TC-005222`
- `TC-005223`
- `TC-005224`
- `TC-005225`
- `TC-005226`
- `TC-005227`
- `TC-005228`
- `TC-005229`
- `TC-005230`
- `TC-005231`
- `TC-005232`
- `TC-005233`
- `TC-005234`
- `TC-005235`
- `TC-005236`
- `TC-005237`
- `TC-005238`
- `TC-005239`
- `TC-005240`
- `TC-005241`
- `TC-005242`
- `TC-005243`
- `TC-005244`
- `TC-005245`
- `TC-005246`
- `TC-005247`
- `TC-005248`
- `TC-005249`
- `TC-005250`
- `TC-005251`
- `TC-005252`
- `TC-005253`
- `TC-005254`
- `TC-005255`
- `TC-005256`
- `TC-005257`
- `TC-005258`
- `TC-005259`
- `TC-005260`
- `TC-005261`
- `TC-005262`
- `TC-005263`
- `TC-005264`
- `TC-005265`
- `TC-005266`
- `TC-005267`
- `TC-005268`
- `TC-005269`
- `TC-005270`
- `TC-005271`
- `TC-005272`
- `TC-005273`
- `TC-005274`
- `TC-005275`
- `TC-005276`
- `TC-005277`
- `TC-005278`
- `TC-005279`
- `TC-005280`
- `TC-005281`
- `TC-005282`
- `TC-005283`
- `TC-005284`
- `TC-005285`
- `TC-005286`
- `TC-005287`
- `TC-005288`
- `TC-005289`
- `TC-005291`
- `TC-005292`
- `TC-005293`
- `TC-005295`
- `TC-005296`
- `TC-005298`
- `TC-005299`
- `TC-005300`
- `TC-005301`
- `TC-005302`
- `TC-005303`
- `TC-005304`
- `TC-005305`
- `TC-005306`
- `TC-005307`
- `TC-005308`
- `TC-005309`
- `TC-005310`
- `TC-005311`

## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
