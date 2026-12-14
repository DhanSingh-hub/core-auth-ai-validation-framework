# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `pinless-cardtype-fix-10b8b55f17` · Filter `pinless-cardtype-fix` · Selection `{"network": ["INTERLINK"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-14T11:24:19.228493+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-14T11:24:21.550399+00:00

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
| Total scenarios / test cases | 75 / 121 |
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
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052515 |  | PASS | test_data/TD-TC-052515.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052517 |  | PASS | test_data/TD-TC-052517.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052518 |  | PASS | test_data/TD-TC-052518.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052519 |  | PASS | test_data/TD-TC-052519.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052521 |  | PASS | test_data/TD-TC-052521.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052522 |  | PASS | test_data/TD-TC-052522.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052526 |  | PASS | step 1: test_data/TD-TC-052526.step1.purchase.json; step 2: test_data/TD-TC-052526.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052527 |  | PASS | step 1: test_data/TD-TC-052527.step1.purchase.json; step 2: test_data/TD-TC-052527.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052528 |  | PASS | step 1: test_data/TD-TC-052528.step1.purchase.json; step 2: test_data/TD-TC-052528.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052529 |  | PASS | step 1: test_data/TD-TC-052529.step1.purchase.json; step 2: test_data/TD-TC-052529.step2.timeout-reversal.json; step 3: test_data/TD-TC-052529.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052530 |  | PASS | step 1: test_data/TD-TC-052530.step1.purchase.json; step 2: test_data/TD-TC-052530.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052531 |  | PASS | step 1: test_data/TD-TC-052531.step1.purchase.json; step 2: test_data/TD-TC-052531.step2.timeout-reversal.json; step 3: test_data/TD-TC-052531.step3.timeout-reversal.json; step 4: test_data/TD-TC-052531.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052532 |  | PASS | step 1: test_data/TD-TC-052532.step1.purchase.json; step 2: test_data/TD-TC-052532.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052534 |  | PASS | test_data/TD-TC-052534.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052535 |  | PASS | test_data/TD-TC-052535.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052536 |  | PASS | test_data/TD-TC-052536.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052438 |  | PASS | test_data/TD-TC-052438.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052439 |  | PASS | test_data/TD-TC-052439.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052440 |  | PASS | test_data/TD-TC-052440.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052441 |  | PASS | test_data/TD-TC-052441.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052442 |  | PASS | test_data/TD-TC-052442.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052443 |  | PASS | test_data/TD-TC-052443.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052444 |  | PASS | test_data/TD-TC-052444.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052445 |  | PASS | test_data/TD-TC-052445.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052446 |  | PASS | test_data/TD-TC-052446.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052447 |  | PASS | test_data/TD-TC-052447.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052448 |  | PASS | test_data/TD-TC-052448.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052449 |  | PASS | test_data/TD-TC-052449.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052450 |  | PASS | test_data/TD-TC-052450.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052451 |  | PASS | step 1: test_data/TD-TC-052451.step1.purchase.json; step 2: test_data/TD-TC-052451.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052452 |  | PASS | step 1: test_data/TD-TC-052452.step1.purchase.json; step 2: test_data/TD-TC-052452.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052453 |  | PASS | step 1: test_data/TD-TC-052453.step1.purchase.json; step 2: test_data/TD-TC-052453.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052454 |  | PASS | step 1: test_data/TD-TC-052454.step1.purchase.json; step 2: test_data/TD-TC-052454.step2.timeout-reversal.json; step 3: test_data/TD-TC-052454.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052455 |  | PASS | step 1: test_data/TD-TC-052455.step1.purchase.json; step 2: test_data/TD-TC-052455.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052456 |  | PASS | step 1: test_data/TD-TC-052456.step1.purchase.json; step 2: test_data/TD-TC-052456.step2.timeout-reversal.json; step 3: test_data/TD-TC-052456.step3.timeout-reversal.json; step 4: test_data/TD-TC-052456.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052457 |  | PASS | step 1: test_data/TD-TC-052457.step1.purchase.json; step 2: test_data/TD-TC-052457.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052458 |  | PASS | test_data/TD-TC-052458.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052460 |  | PASS | test_data/TD-TC-052460.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052461 |  | PASS | test_data/TD-TC-052461.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052577 |  | PASS | test_data/TD-TC-052577.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052579 |  | PASS | test_data/TD-TC-052579.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-052580 |  | PASS | test_data/TD-TC-052580.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052462 |  | PASS | test_data/TD-TC-052462.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052463 |  | PASS | test_data/TD-TC-052463.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052464 |  | PASS | test_data/TD-TC-052464.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052465 |  | PASS | test_data/TD-TC-052465.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052466 |  | PASS | test_data/TD-TC-052466.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052467 |  | PASS | test_data/TD-TC-052467.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052468 |  | PASS | test_data/TD-TC-052468.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052469 |  | PASS | test_data/TD-TC-052469.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052470 |  | PASS | test_data/TD-TC-052470.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052471 |  | PASS | test_data/TD-TC-052471.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052472 |  | PASS | test_data/TD-TC-052472.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052473 |  | PASS | test_data/TD-TC-052473.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052474 |  | PASS | step 1: test_data/TD-TC-052474.step1.purchase.json; step 2: test_data/TD-TC-052474.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052475 |  | PASS | step 1: test_data/TD-TC-052475.step1.purchase.json; step 2: test_data/TD-TC-052475.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052476 |  | PASS | step 1: test_data/TD-TC-052476.step1.purchase.json; step 2: test_data/TD-TC-052476.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052477 |  | PASS | step 1: test_data/TD-TC-052477.step1.purchase.json; step 2: test_data/TD-TC-052477.step2.timeout-reversal.json; step 3: test_data/TD-TC-052477.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052478 |  | PASS | step 1: test_data/TD-TC-052478.step1.purchase.json; step 2: test_data/TD-TC-052478.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052479 |  | PASS | step 1: test_data/TD-TC-052479.step1.purchase.json; step 2: test_data/TD-TC-052479.step2.timeout-reversal.json; step 3: test_data/TD-TC-052479.step3.timeout-reversal.json; step 4: test_data/TD-TC-052479.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052480 |  | PASS | step 1: test_data/TD-TC-052480.step1.purchase.json; step 2: test_data/TD-TC-052480.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052481 |  | PASS | test_data/TD-TC-052481.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052483 |  | PASS | test_data/TD-TC-052483.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052484 |  | PASS | test_data/TD-TC-052484.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052576 |  | PASS | test_data/TD-TC-052576.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-052581 |  | PASS | test_data/TD-TC-052581.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052537 |  | PASS | test_data/TD-TC-052537.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052539 |  | PASS | test_data/TD-TC-052539.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052540 |  | PASS | test_data/TD-TC-052540.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052541 |  | PASS | test_data/TD-TC-052541.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052543 |  | PASS | test_data/TD-TC-052543.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052544 |  | PASS | test_data/TD-TC-052544.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052548 |  | PASS | step 1: test_data/TD-TC-052548.step1.purchase.json; step 2: test_data/TD-TC-052548.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052549 |  | PASS | step 1: test_data/TD-TC-052549.step1.purchase.json; step 2: test_data/TD-TC-052549.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052550 |  | PASS | step 1: test_data/TD-TC-052550.step1.purchase.json; step 2: test_data/TD-TC-052550.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052551 |  | PASS | step 1: test_data/TD-TC-052551.step1.purchase.json; step 2: test_data/TD-TC-052551.step2.timeout-reversal.json; step 3: test_data/TD-TC-052551.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052552 |  | PASS | step 1: test_data/TD-TC-052552.step1.purchase.json; step 2: test_data/TD-TC-052552.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052553 |  | PASS | step 1: test_data/TD-TC-052553.step1.purchase.json; step 2: test_data/TD-TC-052553.step2.timeout-reversal.json; step 3: test_data/TD-TC-052553.step3.timeout-reversal.json; step 4: test_data/TD-TC-052553.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052554 |  | PASS | step 1: test_data/TD-TC-052554.step1.purchase.json; step 2: test_data/TD-TC-052554.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052556 |  | PASS | test_data/TD-TC-052556.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052557 |  | PASS | test_data/TD-TC-052557.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-052558 |  | PASS | test_data/TD-TC-052558.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052485 |  | PASS | test_data/TD-TC-052485.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052486 |  | PASS | test_data/TD-TC-052486.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052487 |  | PASS | test_data/TD-TC-052487.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052488 |  | PASS | test_data/TD-TC-052488.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052489 |  | PASS | test_data/TD-TC-052489.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052491 |  | PASS | test_data/TD-TC-052491.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052492 |  | PASS | test_data/TD-TC-052492.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052496 |  | PASS | test_data/TD-TC-052496.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052497 |  | PASS | test_data/TD-TC-052497.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052498 |  | PASS | test_data/TD-TC-052498.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052499 |  | PASS | step 1: test_data/TD-TC-052499.step1.purchase.json; step 2: test_data/TD-TC-052499.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052500 |  | PASS | step 1: test_data/TD-TC-052500.step1.purchase.json; step 2: test_data/TD-TC-052500.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052501 |  | PASS | step 1: test_data/TD-TC-052501.step1.purchase.json; step 2: test_data/TD-TC-052501.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052502 |  | PASS | step 1: test_data/TD-TC-052502.step1.purchase.json; step 2: test_data/TD-TC-052502.step2.timeout-reversal.json; step 3: test_data/TD-TC-052502.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052503 |  | PASS | step 1: test_data/TD-TC-052503.step1.purchase.json; step 2: test_data/TD-TC-052503.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052504 |  | PASS | step 1: test_data/TD-TC-052504.step1.purchase.json; step 2: test_data/TD-TC-052504.step2.timeout-reversal.json; step 3: test_data/TD-TC-052504.step3.timeout-reversal.json; step 4: test_data/TD-TC-052504.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052505 |  | PASS | step 1: test_data/TD-TC-052505.step1.purchase.json; step 2: test_data/TD-TC-052505.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052508 |  | PASS | test_data/TD-TC-052508.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052509 |  | PASS | test_data/TD-TC-052509.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052510 |  | PASS | test_data/TD-TC-052510.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052511 |  | PASS | test_data/TD-TC-052511.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052512 |  | PASS | test_data/TD-TC-052512.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052513 |  | PASS | test_data/TD-TC-052513.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052514 |  | PASS | test_data/TD-TC-052514.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052569 |  | PASS | test_data/TD-TC-052569.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052570 |  | PASS | step 1: test_data/TD-TC-052570.step1.return.json; step 2: test_data/TD-TC-052570.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052571 |  | PASS | test_data/TD-TC-052571.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT | business_scenario | request | TC-052559 |  | PASS | test_data/TD-TC-052559.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT | business_scenario | request | TC-052560 |  | PASS | step 1: test_data/TD-TC-052560.step1.return.json; step 2: test_data/TD-TC-052560.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-052562 |  | PASS | test_data/TD-TC-052562.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-052563 |  | PASS | step 1: test_data/TD-TC-052563.step1.return.json; step 2: test_data/TD-TC-052563.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-052575 |  | PASS | test_data/TD-TC-052575.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-052578 |  | PASS | test_data/TD-TC-052578.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK | business_scenario | request | TC-052572 |  | PASS | test_data/TD-TC-052572.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK | business_scenario | request | TC-052573 |  | PASS | step 1: test_data/TD-TC-052573.step1.return.json; step 2: test_data/TD-TC-052573.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK | business_scenario | request | TC-052574 |  | PASS | test_data/TD-TC-052574.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE | business_scenario | request | TC-052565 |  | PASS | test_data/TD-TC-052565.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE | business_scenario | request | TC-052566 |  | PASS | step 1: test_data/TD-TC-052566.step1.return.json; step 2: test_data/TD-TC-052566.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE | business_scenario | request | TC-052568 |  | PASS | step 1: test_data/TD-TC-052568.step1.return.json; step 2: test_data/TD-TC-052568.step2.void-return.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-4BD454DF | BUYPASS ATL105 Interlink PINless POS Debit | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |

## 5. Requirement detail

### BR-4BD454DF — FULLY_TRACED · review `pending_review`
> BUYPASS ATL105 Interlink PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052515** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052515 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052515.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052517** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052517 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052517.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052518** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052518 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052518.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052519** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052519 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052519.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052521** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052521 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052521.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052522** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052522 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052522.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052526** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052526 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052526.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052526.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052526.step2.timeout-reversal.json`
  - **TC-052527** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052527 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052527.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052527.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052527.step2.timeout-reversal.json`
  - **TC-052528** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052528 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052528.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052528.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052528.step2.split-tender.json`
  - **TC-052529** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052529 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052529.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052529.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052529.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052529.step3.purchase.json`
  - **TC-052530** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052530.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052530.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052530.step2.timeout-reversal.json`
  - **TC-052531** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052531 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052531.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052531.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052531.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052531.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052531.step4.timeout-reversal.json`
  - **TC-052532** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052532 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052532.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052532.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052532.step2.totals.json`
  - **TC-052534** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052534 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052534.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052535** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052535 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052535.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052536** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052536 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052536.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052438** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052438 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052438.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052439** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052439 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052439.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052440** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052440 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052440.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052441** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052441 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052441.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052442** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052442 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052442.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052443** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052443 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052443.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052444** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052444 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052444.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052445** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052445 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052445.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052446** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052446 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052446.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052447** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052447 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052447.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052448** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052448 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052448.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052449** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052449 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052449.json` — 4 segments, 37 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052450** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052450 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052450.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052451** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052451 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052451.step1.purchase.json` — 4 segments, 54 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052451.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052451.step2.timeout-reversal.json`
  - **TC-052452** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052452 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052452.step1.purchase.json` — 4 segments, 54 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052452.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052452.step2.timeout-reversal.json`
  - **TC-052453** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052453 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052453.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052453.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052453.step2.split-tender.json`
  - **TC-052454** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052454 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052454.step1.purchase.json` — 4 segments, 85 elements (29 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052454.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052454.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052454.step3.purchase.json`
  - **TC-052455** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052455 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052455.step1.purchase.json` — 4 segments, 54 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052455.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052455.step2.timeout-reversal.json`
  - **TC-052456** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052456 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052456.step1.purchase.json` — 4 segments, 94 elements (32 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052456.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052456.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052456.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052456.step4.timeout-reversal.json`
  - **TC-052457** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052457 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052457.step1.purchase.json` — 5 segments, 52 elements (18 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052457.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052457.step2.totals.json`
  - **TC-052458** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052458 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052458.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052460** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052460 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052460.json` — 4 segments, 37 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052461** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052461.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052577** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052577 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052577.json` — 4 segments, 34 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 093` (spec_derived, pNone)
  - **TC-052579** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052579 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052579.json` — 3 segments, 26 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052580** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip — TC-052580 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052580.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAA#` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052462** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052462 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052462.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052463** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052463 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052463.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052464** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052464 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052464.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052465** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052465 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052465.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052466** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052466 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052466.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052467** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052467 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052467.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052468** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052468 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052468.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052469** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052469 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052469.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052470** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052470 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052470.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052471** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052471 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052471.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052472** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052472 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052472.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052473** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052473 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052473.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052474** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052474 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052474.step1.purchase.json` — 4 segments, 54 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052474.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052474.step2.timeout-reversal.json`
  - **TC-052475** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052475 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052475.step1.purchase.json` — 4 segments, 54 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052475.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052475.step2.timeout-reversal.json`
  - **TC-052476** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052476 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052476.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052476.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052476.step2.split-tender.json`
  - **TC-052477** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052477 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052477.step1.purchase.json` — 4 segments, 85 elements (29 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052477.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052477.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052477.step3.purchase.json`
  - **TC-052478** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052478 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052478.step1.purchase.json` — 4 segments, 54 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052478.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052478.step2.timeout-reversal.json`
  - **TC-052479** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052479 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052479.step1.purchase.json` — 4 segments, 94 elements (32 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052479.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052479.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052479.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052479.step4.timeout-reversal.json`
  - **TC-052480** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052480 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052480.step1.purchase.json` — 5 segments, 52 elements (18 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052480.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052480.step2.totals.json`
  - **TC-052481** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052481 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052481.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052483** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052483 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052483.json` — 4 segments, 37 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052484** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052484 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052484.json` — 4 segments, 37 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052576** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052576 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052576.json` — 4 segments, 34 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
  - **TC-052581** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip — TC-052581 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052581.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.LocalDateandLocalTime = 06152514307` (deliberate_violation, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052537** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-052537 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052537.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052539** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-052539 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052539.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052540** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-052540 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052540.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052541** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-052541 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052541.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052543** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-052543 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052543.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052544** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-052544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052544.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052548** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-052548 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052548.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052548.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052548.step2.timeout-reversal.json`
  - **TC-052549** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-052549 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052549.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052549.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052549.step2.timeout-reversal.json`
  - **TC-052550** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-052550 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052550.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052550.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052550.step2.split-tender.json`
  - **TC-052551** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-052551 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052551.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052551.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052551.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052551.step3.purchase.json`
  - **TC-052552** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-052552 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052552.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052552.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052552.step2.timeout-reversal.json`
  - **TC-052553** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-052553 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052553.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052553.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052553.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052553.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052553.step4.timeout-reversal.json`
  - **TC-052554** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-052554 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052554.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052554.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052554.step2.totals.json`
  - **TC-052556** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-052556 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052556.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052557** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-052557 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052557.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052558** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback — TC-052558 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052558.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052485** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052485 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052485.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052486** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052486 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052486.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052487** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052487 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052487.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052488** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052488 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052488.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052489** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052489 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052489.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052491** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052491 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052491.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052492** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052492 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052492.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052496** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052496 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052496.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052497** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052497 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052497.json` — 3 segments, 26 elements (10 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052498** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052498 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052498.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052499** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052499 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052499.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052499.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052499.step2.timeout-reversal.json`
  - **TC-052500** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052500 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052500.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052500.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052500.step2.timeout-reversal.json`
  - **TC-052501** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052501 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052501.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052501.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052501.step2.split-tender.json`
  - **TC-052502** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052502 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052502.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052502.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052502.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052502.step3.purchase.json`
  - **TC-052503** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052503 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052503.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052503.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052503.step2.timeout-reversal.json`
  - **TC-052504** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052504 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052504.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052504.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052504.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052504.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052504.step4.timeout-reversal.json`
  - **TC-052505** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052505.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052505.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052505.step2.totals.json`
  - **TC-052508** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052508 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052508.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052509** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052509 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052509.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052510** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052510 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052510.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052511** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052511 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052511.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052512** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052512 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052512.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052513** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052513 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052513.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052514** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052514 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052514.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052569** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052569 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052569.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052570** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052570 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052570.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052570.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052570.step2.totals.json`
  - **TC-052571** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052571 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052571.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052559** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contact Chip — TC-052559 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052559.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052560** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contact Chip — TC-052560 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052560.step1.return.json` — 5 segments, 52 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052560.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052560.step2.totals.json`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052562** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-052562 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052562.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052563** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-052563 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052563.step1.return.json` — 5 segments, 52 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052563.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052563.step2.totals.json`
  - **TC-052575** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-052575 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052575.json` — 4 segments, 34 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0PQMV` (deliberate_violation, pNone); `100.SegmentLength = 084` (spec_derived, pNone)
  - **TC-052578** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip — TC-052578 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052578.json` — 4 segments, 33 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052572** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback — TC-052572 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052572.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052573** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback — TC-052573 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052573.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052573.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052573.step2.totals.json`
  - **TC-052574** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback — TC-052574 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052574.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052565** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052565 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052565.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052566** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052566 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052566.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052566.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052566.step2.totals.json`
  - **TC-052568** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052568 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052568.step1.return.json` — 3 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052568.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-052568.step2.void-return.json`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`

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
