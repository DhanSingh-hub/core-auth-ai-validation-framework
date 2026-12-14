# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `pinless-cardtype-fix-3dd3c49680` · Filter `pinless-cardtype-fix` · Selection `{"network": ["BANK_OF_AMERICA_DIRECT"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-14T11:15:29.050632+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-14T11:15:31.351204+00:00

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
| Total scenarios / test cases | 30 / 50 |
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
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052279 |  | PASS | test_data/TD-TC-052279.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052281 |  | PASS | test_data/TD-TC-052281.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052282 |  | PASS | test_data/TD-TC-052282.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052283 |  | PASS | test_data/TD-TC-052283.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052285 |  | PASS | test_data/TD-TC-052285.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052286 |  | PASS | test_data/TD-TC-052286.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052290 |  | PASS | step 1: test_data/TD-TC-052290.step1.purchase.json; step 2: test_data/TD-TC-052290.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052291 |  | PASS | step 1: test_data/TD-TC-052291.step1.purchase.json; step 2: test_data/TD-TC-052291.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052292 |  | PASS | step 1: test_data/TD-TC-052292.step1.purchase.json; step 2: test_data/TD-TC-052292.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052293 |  | PASS | step 1: test_data/TD-TC-052293.step1.purchase.json; step 2: test_data/TD-TC-052293.step2.timeout-reversal.json; step 3: test_data/TD-TC-052293.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052294 |  | PASS | step 1: test_data/TD-TC-052294.step1.purchase.json; step 2: test_data/TD-TC-052294.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052295 |  | PASS | step 1: test_data/TD-TC-052295.step1.purchase.json; step 2: test_data/TD-TC-052295.step2.timeout-reversal.json; step 3: test_data/TD-TC-052295.step3.timeout-reversal.json; step 4: test_data/TD-TC-052295.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052296 |  | PASS | step 1: test_data/TD-TC-052296.step1.purchase.json; step 2: test_data/TD-TC-052296.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052298 |  | PASS | test_data/TD-TC-052298.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052299 |  | PASS | test_data/TD-TC-052299.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052300 |  | PASS | test_data/TD-TC-052300.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052311 |  | PASS | test_data/TD-TC-052311.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052249 |  | PASS | test_data/TD-TC-052249.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052250 |  | PASS | test_data/TD-TC-052250.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052251 |  | PASS | test_data/TD-TC-052251.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052252 |  | PASS | test_data/TD-TC-052252.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052253 |  | PASS | test_data/TD-TC-052253.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052255 |  | PASS | test_data/TD-TC-052255.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052256 |  | PASS | test_data/TD-TC-052256.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052260 |  | PASS | test_data/TD-TC-052260.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052261 |  | PASS | test_data/TD-TC-052261.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052262 |  | PASS | test_data/TD-TC-052262.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052263 |  | PASS | step 1: test_data/TD-TC-052263.step1.purchase.json; step 2: test_data/TD-TC-052263.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052264 |  | PASS | step 1: test_data/TD-TC-052264.step1.purchase.json; step 2: test_data/TD-TC-052264.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052265 |  | PASS | step 1: test_data/TD-TC-052265.step1.purchase.json; step 2: test_data/TD-TC-052265.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052266 |  | PASS | step 1: test_data/TD-TC-052266.step1.purchase.json; step 2: test_data/TD-TC-052266.step2.timeout-reversal.json; step 3: test_data/TD-TC-052266.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052267 |  | PASS | step 1: test_data/TD-TC-052267.step1.purchase.json; step 2: test_data/TD-TC-052267.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052268 |  | PASS | step 1: test_data/TD-TC-052268.step1.purchase.json; step 2: test_data/TD-TC-052268.step2.timeout-reversal.json; step 3: test_data/TD-TC-052268.step3.timeout-reversal.json; step 4: test_data/TD-TC-052268.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052269 |  | PASS | step 1: test_data/TD-TC-052269.step1.purchase.json; step 2: test_data/TD-TC-052269.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052272 |  | PASS | test_data/TD-TC-052272.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052273 |  | PASS | test_data/TD-TC-052273.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052274 |  | PASS | test_data/TD-TC-052274.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052275 |  | PASS | test_data/TD-TC-052275.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052276 |  | PASS | test_data/TD-TC-052276.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052277 |  | PASS | test_data/TD-TC-052277.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052278 |  | PASS | test_data/TD-TC-052278.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052309 |  | PASS | test_data/TD-TC-052309.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052310 |  | PASS | test_data/TD-TC-052310.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052305 |  | PASS | test_data/TD-TC-052305.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052306 |  | PASS | step 1: test_data/TD-TC-052306.step1.return.json; step 2: test_data/TD-TC-052306.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052307 |  | PASS | test_data/TD-TC-052307.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-052301 |  | PASS | test_data/TD-TC-052301.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-052302 |  | PASS | step 1: test_data/TD-TC-052302.step1.return.json; step 2: test_data/TD-TC-052302.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-052304 |  | PASS | step 1: test_data/TD-TC-052304.step1.return.json; step 2: test_data/TD-TC-052304.step2.void-return.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-052308 |  | PASS | test_data/TD-TC-052308.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-EF3DD961 | BUYPASS ATL105 Bank of America Direct PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |

## 5. Requirement detail

### BR-EF3DD961 — FULLY_TRACED · review `pending_review`
> BUYPASS ATL105 Bank of America Direct PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052279** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052279 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052279.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052281** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052281 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052281.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052282** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052282 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052282.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052283** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052283 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052283.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052285** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052285 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052285.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052286** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052286 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052286.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052290** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052290 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052290.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052290.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052290.step2.timeout-reversal.json`
  - **TC-052291** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052291 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052291.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052291.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052291.step2.timeout-reversal.json`
  - **TC-052292** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052292 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052292.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052292.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052292.step2.split-tender.json`
  - **TC-052293** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052293 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052293.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052293.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052293.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052293.step3.purchase.json`
  - **TC-052294** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052294 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052294.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052294.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052294.step2.timeout-reversal.json`
  - **TC-052295** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052295 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052295.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052295.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052295.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052295.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052295.step4.timeout-reversal.json`
  - **TC-052296** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052296 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052296.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052296.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052296.step2.totals.json`
  - **TC-052298** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052298 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052298.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052299** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052299 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052299.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052300** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052300 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052300.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052311** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052311 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052311.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 093` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052249** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052249 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052249.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052250** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052250 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052250.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052251** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052251 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052251.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052252** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052252 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052252.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052253** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052253 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052253.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052255** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052255 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052255.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052256** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052256 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052256.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052260** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052260 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052260.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052261** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052261 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052261.json` — 3 segments, 26 elements (10 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052262** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052262 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052262.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052263** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052263 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052263.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052263.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052263.step2.timeout-reversal.json`
  - **TC-052264** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052264 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052264.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052264.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052264.step2.timeout-reversal.json`
  - **TC-052265** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052265 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052265.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052265.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052265.step2.split-tender.json`
  - **TC-052266** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052266 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052266.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052266.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052266.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052266.step3.purchase.json`
  - **TC-052267** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052267 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052267.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052267.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052267.step2.timeout-reversal.json`
  - **TC-052268** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052268 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052268.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052268.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052268.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052268.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052268.step4.timeout-reversal.json`
  - **TC-052269** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052269 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052269.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052269.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052269.step2.totals.json`
  - **TC-052272** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052272 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052272.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052273** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052273 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052273.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052274** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052274 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052274.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052275** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052275 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052275.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052276** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052276 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052276.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052277** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052277 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052277.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052278** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052278 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052278.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052309** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052309 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052309.json` — 3 segments, 22 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
  - **TC-052310** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052310 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052310.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052305** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052305 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052305.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052306** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052306 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052306.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052306.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052306.step2.totals.json`
  - **TC-052307** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052307 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052307.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052301** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052301 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052301.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052302** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052302 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052302.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052302.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052302.step2.totals.json`
  - **TC-052304** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052304 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052304.step1.return.json` — 3 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052304.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-052304.step2.void-return.json`
  - **TC-052308** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052308 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052308.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0PQMV` (deliberate_violation, pNone); `100.SegmentLength = 084` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America Direct PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`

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
