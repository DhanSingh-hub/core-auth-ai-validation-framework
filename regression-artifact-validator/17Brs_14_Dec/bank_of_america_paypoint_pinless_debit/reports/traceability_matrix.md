# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `pinless-cardtype-fix-7d3a7e77b4` · Filter `pinless-cardtype-fix` · Selection `{"network": ["BANK_OF_AMERICA_PAYPOINT"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-14T11:10:16.646012+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-14T11:10:18.989724+00:00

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
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052153 |  | PASS | test_data/TD-TC-052153.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052155 |  | PASS | test_data/TD-TC-052155.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052156 |  | PASS | test_data/TD-TC-052156.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052157 |  | PASS | test_data/TD-TC-052157.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052159 |  | PASS | test_data/TD-TC-052159.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052160 |  | PASS | test_data/TD-TC-052160.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052164 |  | PASS | step 1: test_data/TD-TC-052164.step1.purchase.json; step 2: test_data/TD-TC-052164.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052165 |  | PASS | step 1: test_data/TD-TC-052165.step1.purchase.json; step 2: test_data/TD-TC-052165.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052166 |  | PASS | step 1: test_data/TD-TC-052166.step1.purchase.json; step 2: test_data/TD-TC-052166.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052167 |  | PASS | step 1: test_data/TD-TC-052167.step1.purchase.json; step 2: test_data/TD-TC-052167.step2.timeout-reversal.json; step 3: test_data/TD-TC-052167.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052168 |  | PASS | step 1: test_data/TD-TC-052168.step1.purchase.json; step 2: test_data/TD-TC-052168.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052169 |  | PASS | step 1: test_data/TD-TC-052169.step1.purchase.json; step 2: test_data/TD-TC-052169.step2.timeout-reversal.json; step 3: test_data/TD-TC-052169.step3.timeout-reversal.json; step 4: test_data/TD-TC-052169.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052170 |  | PASS | step 1: test_data/TD-TC-052170.step1.purchase.json; step 2: test_data/TD-TC-052170.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052172 |  | PASS | test_data/TD-TC-052172.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052173 |  | PASS | test_data/TD-TC-052173.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052174 |  | PASS | test_data/TD-TC-052174.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052185 |  | PASS | test_data/TD-TC-052185.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052123 |  | PASS | test_data/TD-TC-052123.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052124 |  | PASS | test_data/TD-TC-052124.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052125 |  | PASS | test_data/TD-TC-052125.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052126 |  | PASS | test_data/TD-TC-052126.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052127 |  | PASS | test_data/TD-TC-052127.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052129 |  | PASS | test_data/TD-TC-052129.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052130 |  | PASS | test_data/TD-TC-052130.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052134 |  | PASS | test_data/TD-TC-052134.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052135 |  | PASS | test_data/TD-TC-052135.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052136 |  | PASS | test_data/TD-TC-052136.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052137 |  | PASS | step 1: test_data/TD-TC-052137.step1.purchase.json; step 2: test_data/TD-TC-052137.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052138 |  | PASS | step 1: test_data/TD-TC-052138.step1.purchase.json; step 2: test_data/TD-TC-052138.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052139 |  | PASS | step 1: test_data/TD-TC-052139.step1.purchase.json; step 2: test_data/TD-TC-052139.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052140 |  | PASS | step 1: test_data/TD-TC-052140.step1.purchase.json; step 2: test_data/TD-TC-052140.step2.timeout-reversal.json; step 3: test_data/TD-TC-052140.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052141 |  | PASS | step 1: test_data/TD-TC-052141.step1.purchase.json; step 2: test_data/TD-TC-052141.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052142 |  | PASS | step 1: test_data/TD-TC-052142.step1.purchase.json; step 2: test_data/TD-TC-052142.step2.timeout-reversal.json; step 3: test_data/TD-TC-052142.step3.timeout-reversal.json; step 4: test_data/TD-TC-052142.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052143 |  | PASS | step 1: test_data/TD-TC-052143.step1.purchase.json; step 2: test_data/TD-TC-052143.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052146 |  | PASS | test_data/TD-TC-052146.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052147 |  | PASS | test_data/TD-TC-052147.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052148 |  | PASS | test_data/TD-TC-052148.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052149 |  | PASS | test_data/TD-TC-052149.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052150 |  | PASS | test_data/TD-TC-052150.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052151 |  | PASS | test_data/TD-TC-052151.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052152 |  | PASS | test_data/TD-TC-052152.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052183 |  | PASS | test_data/TD-TC-052183.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052184 |  | PASS | test_data/TD-TC-052184.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052179 |  | PASS | test_data/TD-TC-052179.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052180 |  | PASS | step 1: test_data/TD-TC-052180.step1.return.json; step 2: test_data/TD-TC-052180.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052181 |  | PASS | test_data/TD-TC-052181.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-052175 |  | PASS | test_data/TD-TC-052175.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-052176 |  | PASS | step 1: test_data/TD-TC-052176.step1.return.json; step 2: test_data/TD-TC-052176.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-052178 |  | PASS | step 1: test_data/TD-TC-052178.step1.return.json; step 2: test_data/TD-TC-052178.step2.void-return.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-052182 |  | PASS | test_data/TD-TC-052182.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-770DD73D | BUYPASS ATL105 Bank of America PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |

## 5. Requirement detail

### BR-770DD73D — FULLY_TRACED · review `pending_review`
> BUYPASS ATL105 Bank of America PayPoint PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052153** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052153 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052153.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052155** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052155 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052155.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052156** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052156 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052156.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052157** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052157 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052157.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052159** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052159 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052159.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052160** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052160 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052160.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052164** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052164 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052164.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052164.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052164.step2.timeout-reversal.json`
  - **TC-052165** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052165 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052165.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052165.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052165.step2.timeout-reversal.json`
  - **TC-052166** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052166 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052166.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052166.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052166.step2.split-tender.json`
  - **TC-052167** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052167 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052167.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052167.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052167.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052167.step3.purchase.json`
  - **TC-052168** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052168 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052168.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052168.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052168.step2.timeout-reversal.json`
  - **TC-052169** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052169 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052169.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052169.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052169.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052169.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052169.step4.timeout-reversal.json`
  - **TC-052170** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052170 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052170.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052170.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052170.step2.totals.json`
  - **TC-052172** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052172 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052172.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052173** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052173 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052173.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052174** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052174 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052174.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052185** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052185 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052185.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 093` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052123** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052123 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052123.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052124** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052124 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052124.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052125** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052125 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052125.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052126** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052126 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052126.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052127** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052127 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052127.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052129** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052129 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052129.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052130** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052130 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052130.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052134** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052134 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052134.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052135** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052135 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052135.json` — 3 segments, 26 elements (10 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052136** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052136 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052136.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052137** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052137 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052137.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052137.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052137.step2.timeout-reversal.json`
  - **TC-052138** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052138 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052138.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052138.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052138.step2.timeout-reversal.json`
  - **TC-052139** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052139 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052139.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052139.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052139.step2.split-tender.json`
  - **TC-052140** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052140 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052140.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052140.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052140.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052140.step3.purchase.json`
  - **TC-052141** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052141 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052141.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052141.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052141.step2.timeout-reversal.json`
  - **TC-052142** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052142 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052142.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052142.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052142.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052142.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052142.step4.timeout-reversal.json`
  - **TC-052143** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052143 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052143.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052143.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052143.step2.totals.json`
  - **TC-052146** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052146 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052146.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052147** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052147 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052147.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052148** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052148 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052148.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052149** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052149 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052149.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052150** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052150 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052150.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052151** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052151 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052151.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052152** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052152 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052152.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052183** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052183 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052183.json` — 3 segments, 22 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
  - **TC-052184** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052184 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052184.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052179** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052179 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052179.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052180** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052180 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052180.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052180.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052180.step2.totals.json`
  - **TC-052181** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052181 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052181.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052175** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052175 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052175.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052176** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052176 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052176.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052176.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052176.step2.totals.json`
  - **TC-052178** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052178 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052178.step1.return.json` — 3 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052178.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-052178.step2.void-return.json`
  - **TC-052182** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052182 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052182.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0PQMV` (deliberate_violation, pNone); `100.SegmentLength = 084` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`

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
