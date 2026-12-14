# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `pinless-cardtype-fix-274e6b9069` · Filter `pinless-cardtype-fix` · Selection `{"network": ["WELLS_FARGO_PAYPOINT"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-14T11:12:44.916156+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-14T11:12:47.235101+00:00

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
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052216 |  | PASS | test_data/TD-TC-052216.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052218 |  | PASS | test_data/TD-TC-052218.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052219 |  | PASS | test_data/TD-TC-052219.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052220 |  | PASS | test_data/TD-TC-052220.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052222 |  | PASS | test_data/TD-TC-052222.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052223 |  | PASS | test_data/TD-TC-052223.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052227 |  | PASS | step 1: test_data/TD-TC-052227.step1.purchase.json; step 2: test_data/TD-TC-052227.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052228 |  | PASS | step 1: test_data/TD-TC-052228.step1.purchase.json; step 2: test_data/TD-TC-052228.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052229 |  | PASS | step 1: test_data/TD-TC-052229.step1.purchase.json; step 2: test_data/TD-TC-052229.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052230 |  | PASS | step 1: test_data/TD-TC-052230.step1.purchase.json; step 2: test_data/TD-TC-052230.step2.timeout-reversal.json; step 3: test_data/TD-TC-052230.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052231 |  | PASS | step 1: test_data/TD-TC-052231.step1.purchase.json; step 2: test_data/TD-TC-052231.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052232 |  | PASS | step 1: test_data/TD-TC-052232.step1.purchase.json; step 2: test_data/TD-TC-052232.step2.timeout-reversal.json; step 3: test_data/TD-TC-052232.step3.timeout-reversal.json; step 4: test_data/TD-TC-052232.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052233 |  | PASS | step 1: test_data/TD-TC-052233.step1.purchase.json; step 2: test_data/TD-TC-052233.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052235 |  | PASS | test_data/TD-TC-052235.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052236 |  | PASS | test_data/TD-TC-052236.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052237 |  | PASS | test_data/TD-TC-052237.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052248 |  | PASS | test_data/TD-TC-052248.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052186 |  | PASS | test_data/TD-TC-052186.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052187 |  | PASS | test_data/TD-TC-052187.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052188 |  | PASS | test_data/TD-TC-052188.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052189 |  | PASS | test_data/TD-TC-052189.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052190 |  | PASS | test_data/TD-TC-052190.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052192 |  | PASS | test_data/TD-TC-052192.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052193 |  | PASS | test_data/TD-TC-052193.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052197 |  | PASS | test_data/TD-TC-052197.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052198 |  | PASS | test_data/TD-TC-052198.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052199 |  | PASS | test_data/TD-TC-052199.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052200 |  | PASS | step 1: test_data/TD-TC-052200.step1.purchase.json; step 2: test_data/TD-TC-052200.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052201 |  | PASS | step 1: test_data/TD-TC-052201.step1.purchase.json; step 2: test_data/TD-TC-052201.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052202 |  | PASS | step 1: test_data/TD-TC-052202.step1.purchase.json; step 2: test_data/TD-TC-052202.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052203 |  | PASS | step 1: test_data/TD-TC-052203.step1.purchase.json; step 2: test_data/TD-TC-052203.step2.timeout-reversal.json; step 3: test_data/TD-TC-052203.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052204 |  | PASS | step 1: test_data/TD-TC-052204.step1.purchase.json; step 2: test_data/TD-TC-052204.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052205 |  | PASS | step 1: test_data/TD-TC-052205.step1.purchase.json; step 2: test_data/TD-TC-052205.step2.timeout-reversal.json; step 3: test_data/TD-TC-052205.step3.timeout-reversal.json; step 4: test_data/TD-TC-052205.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052206 |  | PASS | step 1: test_data/TD-TC-052206.step1.purchase.json; step 2: test_data/TD-TC-052206.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052209 |  | PASS | test_data/TD-TC-052209.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052210 |  | PASS | test_data/TD-TC-052210.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052211 |  | PASS | test_data/TD-TC-052211.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052212 |  | PASS | test_data/TD-TC-052212.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052213 |  | PASS | test_data/TD-TC-052213.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052214 |  | PASS | test_data/TD-TC-052214.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052215 |  | PASS | test_data/TD-TC-052215.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052246 |  | PASS | test_data/TD-TC-052246.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052247 |  | PASS | test_data/TD-TC-052247.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052242 |  | PASS | test_data/TD-TC-052242.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052243 |  | PASS | step 1: test_data/TD-TC-052243.step1.return.json; step 2: test_data/TD-TC-052243.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052244 |  | PASS | test_data/TD-TC-052244.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-052238 |  | PASS | test_data/TD-TC-052238.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-052239 |  | PASS | step 1: test_data/TD-TC-052239.step1.return.json; step 2: test_data/TD-TC-052239.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-052241 |  | PASS | step 1: test_data/TD-TC-052241.step1.return.json; step 2: test_data/TD-TC-052241.step2.void-return.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-052245 |  | PASS | test_data/TD-TC-052245.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E35E1087 | BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit | TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |

## 5. Requirement detail

### BR-E35E1087 — FULLY_TRACED · review `pending_review`
> BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052216** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052216 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052216.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052218** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052218 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052218.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052219** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052219 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052219.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052220** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052220 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052220.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052222** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052222 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052222.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052223** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052223 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052223.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052227** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052227 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052227.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052227.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052227.step2.timeout-reversal.json`
  - **TC-052228** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052228 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052228.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052228.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052228.step2.timeout-reversal.json`
  - **TC-052229** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052229 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052229.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052229.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052229.step2.split-tender.json`
  - **TC-052230** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052230 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052230.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052230.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052230.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052230.step3.purchase.json`
  - **TC-052231** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052231 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052231.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052231.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052231.step2.timeout-reversal.json`
  - **TC-052232** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052232 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052232.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052232.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052232.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052232.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052232.step4.timeout-reversal.json`
  - **TC-052233** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052233 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052233.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052233.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052233.step2.totals.json`
  - **TC-052235** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052235 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052235.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052236** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052236 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052236.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052237** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052237 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052237.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052248** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052248 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052248.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 093` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052186** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052186 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052186.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052187** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052187 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052187.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052188** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052188 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052188.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052189** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052189 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052189.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052190** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052190 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052190.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052192** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052192 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052192.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052193** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052193 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052193.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052197** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052197 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052197.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052198** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052198 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052198.json` — 3 segments, 26 elements (10 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052199** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052199 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052199.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052200** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052200 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052200.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052200.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052200.step2.timeout-reversal.json`
  - **TC-052201** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052201 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052201.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052201.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052201.step2.timeout-reversal.json`
  - **TC-052202** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052202 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052202.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052202.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052202.step2.split-tender.json`
  - **TC-052203** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052203 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052203.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052203.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052203.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052203.step3.purchase.json`
  - **TC-052204** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052204 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052204.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052204.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052204.step2.timeout-reversal.json`
  - **TC-052205** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052205 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052205.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052205.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052205.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052205.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052205.step4.timeout-reversal.json`
  - **TC-052206** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052206 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052206.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052206.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052206.step2.totals.json`
  - **TC-052209** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052209 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052209.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052210** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052210 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052210.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052211** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052211 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052211.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052212** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052212 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052212.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052213** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052213 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052213.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052214** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052214 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052214.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052215** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052215 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052215.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052246** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052246 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052246.json` — 3 segments, 22 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
  - **TC-052247** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052247 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052247.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052242** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052242 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052242.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052243** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052243 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052243.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052243.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052243.step2.totals.json`
  - **TC-052244** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052244 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052244.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052238** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052238 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052238.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052239** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052239 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052239.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052239.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052239.step2.totals.json`
  - **TC-052241** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052241 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052241.step1.return.json` — 3 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052241.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-052241.step2.void-return.json`
  - **TC-052245** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052245 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052245.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0PQMV` (deliberate_violation, pNone); `100.SegmentLength = 084` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-WELLS_FARGO_PAYPOINT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`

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
