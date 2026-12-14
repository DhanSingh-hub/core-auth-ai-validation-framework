# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-396807af4c` · Filter `full-atl105` · Selection `{"network": ["INTERLINK"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T14:26:59.996835+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T14:27:02.078914+00:00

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
| Total scenarios / test cases | 75 / 172 |
| Orphan scenarios / test cases | 0 / 0 |
| Response-side scenarios linked | 0 |
| Requirements traced via response-side chain only | 0 |

## 2. How to read this document

Section 5 has one entry per business requirement, walking Requirement -> Scenario -> Test Case -> Test Data in order. Each scenario carries its own `chain_side`: `request` is a scenario composed into its own sendable test case as usual; `response` is a scenario about a RESPONSE message (e.g. a field/business rule on 'X Response') that can never be composed into its own test case, instead linked to the REQUEST test case(s) that actually expect that response (test_generation/response_side_mapper.py). `trace_status` combines both chains for a requirement: `FULLY_TRACED` means concrete test data was resolved on disk via EITHER chain; `TEST_CASE_NO_DATA`, `SCENARIO_ONLY` and `REQUIREMENT_ONLY` name the first missing link; `BROKEN_LINK` means a downstream artifact points at an ID that no longer exists upstream. Section 3 lists only the gaps; section 4 is the flat row-per-leaf view for spreadsheet use, carrying its own `Chain` column.

## 3. Coverage gaps (requirements not fully traced)

| Requirement | Segment | Status | Gap reason | Suggested action | Source page |
| --- | --- | --- | --- | --- | --- |
| BR-4BD454DF | UNMAPPED | TEST_CASE_NO_DATA | Test cases exist but no test data file resolves on disk. | Re-run Test Case Generation to regenerate test data files. | 106 |

## 4. Full matrix

| Requirement | Statement (truncated) | Scenario | Type | Chain | Test Case | Priority | Verification | Test Data File | Status | Review (BR / Scenario / TC) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016252 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016253 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016254 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016255 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016256 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016257 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016258 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016259 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016260 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016261 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016262 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016263 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016264 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016265 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016266 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016267 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016268 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016269 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016270 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016271 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016272 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016273 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016274 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016275 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016276 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016277 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016278 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016279 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016155 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016156 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016157 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016158 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016159 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016160 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016161 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016162 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016163 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016164 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016165 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016166 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016167 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016168 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016169 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016170 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016171 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016172 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016173 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016174 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016175 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016176 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016177 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016178 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016179 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016180 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016182 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016183 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016184 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016328 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016330 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016331 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016185 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016186 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016187 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016188 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016189 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016190 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016191 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016192 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016193 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016194 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016195 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016196 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016197 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016198 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016199 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016200 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016201 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016202 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016203 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016204 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016205 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016206 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016207 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016208 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016209 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016211 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016212 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016213 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016327 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-016332 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016280 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016281 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016282 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016283 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016284 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016285 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016286 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016287 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016288 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016289 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016290 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016291 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016292 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016293 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016294 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016295 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016296 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016297 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016298 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016299 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016300 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016301 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016302 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016303 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016304 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016305 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016306 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-016307 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016214 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016215 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016216 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016217 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016218 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016219 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016220 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016221 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016222 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016223 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016224 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016225 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016226 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016227 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016228 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016229 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016230 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016231 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016232 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016233 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016234 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016235 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016236 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016237 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016238 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016239 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016240 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016242 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016243 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016244 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016245 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016246 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016247 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016248 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016249 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016250 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016251 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016320 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016321 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016322 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT | business_scenario | request | TC-016308 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT | business_scenario | request | TC-016309 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT | business_scenario | request | TC-016310 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-016312 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-016313 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-016314 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-016326 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-016329 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK | business_scenario | request | TC-016323 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK | business_scenario | request | TC-016324 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK | business_scenario | request | TC-016325 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE | business_scenario | request | TC-016316 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE | business_scenario | request | TC-016317 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE | business_scenario | request | TC-016319 |  | PASS |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | TEST_CASE_NO_DATA | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-4BD454DF — TEST_CASE_NO_DATA · review `dev_approved`
> BUYPASS ATL105 Interlink PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016252** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016252 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016252 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016253** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016253 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016253 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016254** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016254 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016254 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016255** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016255 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016255 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016256** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016256 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016256 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016257** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016257 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016257 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016258** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016258 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016258 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016259** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016259 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016259 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016260** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016260 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016260 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016261** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016261 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016261 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016262** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016262 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016262 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016263** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016263 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016263 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016264** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016264 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016264 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016265** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016265 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016265 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016266** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016266 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016266 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-016267** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016267 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016267 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-016268** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016268 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016268 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-016269** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016269 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016269 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-016270** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016270 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016270 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-016271** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016271 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016271 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-016272** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016272 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016272 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-016273** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016273 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016273 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-016274** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016274 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016274 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016275** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016275 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016275 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016276** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016276 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016276 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016277** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016277 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016277 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016278** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016278 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016278 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016279** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-016279 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016279 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016155** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016155 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016155 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016156** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016156 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016156 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016157** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016157 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016157 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016158** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016158 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016158 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016159** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016159 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016159 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016160** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016160 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016160 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016161** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016161 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016161 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016162** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016162 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016162 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016163** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016163 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016163 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016164** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016164 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016164 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016165** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016165 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016165 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016166** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016166 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016166 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016167** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016167 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016167 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016168** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016168 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016168 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016169** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016169 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016169 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016170** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016170 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016170 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016171** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016171 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016171 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-016172** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016172 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016172 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-016173** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016173 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016173 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-016174** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016174 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016174 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-016175** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016175 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016175 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-016176** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016176 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016176 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-016177** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016177 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016177 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-016178** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016178 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016178 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-016179** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016179 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016179 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016180** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016180 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016180 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016182** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016182 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016182 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016183** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016183 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016183 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016184** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016184 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016184 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016328** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016328 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016328 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016330** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016330 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016330 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016331** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-016331 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016331 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016185** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016185 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016185 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016186** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016186 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016186 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016187** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016187 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016187 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016188** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016188 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016188 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016189** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016189 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016189 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016190** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016190 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016190 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016191** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016191 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016191 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016192** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016192 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016192 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016193** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016193 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016193 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016194** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016194 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016194 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016195** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016195 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016195 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016196** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016196 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016196 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016197** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016197 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016197 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016198** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016198 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016198 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016199** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016199 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016199 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016200** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016200 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016200 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-016201** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016201 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016201 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-016202** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016202 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016202 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-016203** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016203 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016203 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-016204** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016204 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016204 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-016205** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016205 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016205 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-016206** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016206 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016206 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-016207** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016207 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016207 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-016208** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016208 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016208 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016209** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016209 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016209 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016211** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016211 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016211 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016212** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016212 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016212 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016213** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016213 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016213 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016327** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016327 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016327 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016332** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-016332 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016332 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016280** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016280 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016280 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016281** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016281 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016281 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016282** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016282 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016282 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016283** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016283 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016283 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016284** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016284 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016284 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016285** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016285 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016285 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016286** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016286 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016286 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016287** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016287 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016287 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016288** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016288 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016288 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016289** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016289 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016289 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016290** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016290 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016290 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016291** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016291 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016291 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016292** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016292 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016292 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016293** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016293 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016293 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016294** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016294 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016294 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-016295** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016295 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016295 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-016296** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016296 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016296 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-016297** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016297 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016297 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-016298** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016298 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016298 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-016299** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016299 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016299 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-016300** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016300 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016300 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-016301** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016301 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016301 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-016302** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016302 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016302 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016303** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016303 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016303 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016304** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016304 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016304 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016305** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016305 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016305 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016306** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016306 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016306 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016307** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-016307 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016307 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016214** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016214 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016214 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016215** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016215 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016215 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016216** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016216 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016216 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016217** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016217 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016217 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016218** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016218 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016218 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016219** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016219 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016219 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016220** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016220 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016220 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016221** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016221 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016221 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016222** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016222 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016222 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016223** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016223 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016223 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016224** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016224 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016224 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016225** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016225 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016225 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016226** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016226 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016226 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016227** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016227 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016227 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016228** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016228 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016228 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016229** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016229 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016229 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016230** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016230 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016230 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016231** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016231 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016231 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-016232** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016232 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016232 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-016233** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016233 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016233 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (split_tender, Purchase/Capture): `no file`
  - **TC-016234** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016234 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016234 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (purchase, Purchase/Capture): `no file`
  - **TC-016235** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016235 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016235 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-016236** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016236 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016236 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (timeout_reversal, Time-out Reversal): `no file`
    - Step 4 (timeout_reversal, Time-out Reversal): `no file`
  - **TC-016237** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016237 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016237 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (timeout_reversal, Time-out Reversal): `no file`
    - Step 3 (totals, TOTALS): `no file`
  - **TC-016238** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016238 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016238 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (purchase, Purchase/Capture): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-016239** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016239 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016239 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016240** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016240 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016240 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016242** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016242 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016242 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016243** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016243 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016243 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016244** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016244 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016244 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016245** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016245 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016245 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016246** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016246 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016246 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016247** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016247 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016247 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016248** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016248 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016248 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016249** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016249 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016249 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016250** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016250 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016250 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016251** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-016251 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016251 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016320** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-016320 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016320 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016321** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-016321 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016321 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-016322** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-016322 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016322 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016308** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contact Chip — TC-016308 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016308 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016309** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contact Chip — TC-016309 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016309 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-016310** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contact Chip — TC-016310 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016310 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016312** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-016312 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016312 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016313** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-016313 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016313 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-016314** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-016314 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016314 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016326** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-016326 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016326 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016329** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-016329 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016329 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016323** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback — TC-016323 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016323 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016324** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback — TC-016324 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016324 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-016325** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback — TC-016325 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016325 was not found on disk. Re-run Test Case Generation to regenerate test data files._
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016316** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe — TC-016316 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016316 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-016317** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe — TC-016317 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016317 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (totals, TOTALS): `no file`
  - **TC-016319** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe — TC-016319 · `None` · verification `PASS` · review `pending_sme`
    - Test data: _Expected test data file for TC-016319 was not found on disk. Re-run Test Case Generation to regenerate test data files._
    - Step 1 (return, Merchandise Return): `no file`
    - Step 2 (void_return, Void of a Merchandise Return): `no file`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

**Test cases whose test data file did not resolve:**
- `TC-016155`
- `TC-016156`
- `TC-016157`
- `TC-016158`
- `TC-016159`
- `TC-016160`
- `TC-016161`
- `TC-016162`
- `TC-016163`
- `TC-016164`
- `TC-016165`
- `TC-016166`
- `TC-016167`
- `TC-016168`
- `TC-016169`
- `TC-016170`
- `TC-016171`
- `TC-016172`
- `TC-016173`
- `TC-016174`
- `TC-016175`
- `TC-016176`
- `TC-016177`
- `TC-016178`
- `TC-016179`
- `TC-016180`
- `TC-016182`
- `TC-016183`
- `TC-016184`
- `TC-016185`
- `TC-016186`
- `TC-016187`
- `TC-016188`
- `TC-016189`
- `TC-016190`
- `TC-016191`
- `TC-016192`
- `TC-016193`
- `TC-016194`
- `TC-016195`
- `TC-016196`
- `TC-016197`
- `TC-016198`
- `TC-016199`
- `TC-016200`
- `TC-016201`
- `TC-016202`
- `TC-016203`
- `TC-016204`
- `TC-016205`
- `TC-016206`
- `TC-016207`
- `TC-016208`
- `TC-016209`
- `TC-016211`
- `TC-016212`
- `TC-016213`
- `TC-016214`
- `TC-016215`
- `TC-016216`
- `TC-016217`
- `TC-016218`
- `TC-016219`
- `TC-016220`
- `TC-016221`
- `TC-016222`
- `TC-016223`
- `TC-016224`
- `TC-016225`
- `TC-016226`
- `TC-016227`
- `TC-016228`
- `TC-016229`
- `TC-016230`
- `TC-016231`
- `TC-016232`
- `TC-016233`
- `TC-016234`
- `TC-016235`
- `TC-016236`
- `TC-016237`
- `TC-016238`
- `TC-016239`
- `TC-016240`
- `TC-016242`
- `TC-016243`
- `TC-016244`
- `TC-016245`
- `TC-016246`
- `TC-016247`
- `TC-016248`
- `TC-016249`
- `TC-016250`
- `TC-016251`
- `TC-016252`
- `TC-016253`
- `TC-016254`
- `TC-016255`
- `TC-016256`
- `TC-016257`
- `TC-016258`
- `TC-016259`
- `TC-016260`
- `TC-016261`
- `TC-016262`
- `TC-016263`
- `TC-016264`
- `TC-016265`
- `TC-016266`
- `TC-016267`
- `TC-016268`
- `TC-016269`
- `TC-016270`
- `TC-016271`
- `TC-016272`
- `TC-016273`
- `TC-016274`
- `TC-016275`
- `TC-016276`
- `TC-016277`
- `TC-016278`
- `TC-016279`
- `TC-016280`
- `TC-016281`
- `TC-016282`
- `TC-016283`
- `TC-016284`
- `TC-016285`
- `TC-016286`
- `TC-016287`
- `TC-016288`
- `TC-016289`
- `TC-016290`
- `TC-016291`
- `TC-016292`
- `TC-016293`
- `TC-016294`
- `TC-016295`
- `TC-016296`
- `TC-016297`
- `TC-016298`
- `TC-016299`
- `TC-016300`
- `TC-016301`
- `TC-016302`
- `TC-016303`
- `TC-016304`
- `TC-016305`
- `TC-016306`
- `TC-016307`
- `TC-016308`
- `TC-016309`
- `TC-016310`
- `TC-016312`
- `TC-016313`
- `TC-016314`
- `TC-016316`
- `TC-016317`
- `TC-016319`
- `TC-016320`
- `TC-016321`
- `TC-016322`
- `TC-016323`
- `TC-016324`
- `TC-016325`
- `TC-016326`
- `TC-016327`
- `TC-016328`
- `TC-016329`
- `TC-016330`
- `TC-016331`
- `TC-016332`

## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
