# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-4bc1518c99` · Filter `full-atl105` · Selection `{"network": ["BANK_OF_AMERICA_DELUXE"], "platform": ["BUYPASS"], "program": ["EBT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T14:34:27.916250+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T14:34:29.966271+00:00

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
| Total scenarios / test cases | 84 / 148 |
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
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016954 |  | PASS | test_data/TD-TC-016954.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016955 |  | PASS | test_data/TD-TC-016955.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016956 |  | PASS | step 1: test_data/TD-TC-016956.step1.balance-inquiry.json; step 2: test_data/TD-TC-016956.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016957 |  | PASS | test_data/TD-TC-016957.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-016962 |  | PASS | test_data/TD-TC-016962.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-016963 |  | PASS | test_data/TD-TC-016963.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-016964 |  | PASS | step 1: test_data/TD-TC-016964.step1.balance-inquiry.json; step 2: test_data/TD-TC-016964.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-016965 |  | PASS | test_data/TD-TC-016965.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-016950 |  | PASS | test_data/TD-TC-016950.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-016951 |  | PASS | test_data/TD-TC-016951.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-016952 |  | PASS | step 1: test_data/TD-TC-016952.step1.balance-inquiry.json; step 2: test_data/TD-TC-016952.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-016958 |  | PASS | test_data/TD-TC-016958.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-016959 |  | PASS | test_data/TD-TC-016959.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-016960 |  | PASS | step 1: test_data/TD-TC-016960.step1.balance-inquiry.json; step 2: test_data/TD-TC-016960.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-016961 |  | PASS | test_data/TD-TC-016961.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016825 |  | PASS | test_data/TD-TC-016825.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016826 |  | PASS | test_data/TD-TC-016826.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016828 |  | PASS | test_data/TD-TC-016828.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016829 |  | PASS | test_data/TD-TC-016829.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016830 |  | PASS | test_data/TD-TC-016830.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016832 |  | PASS | test_data/TD-TC-016832.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016833 |  | PASS | test_data/TD-TC-016833.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016837 |  | PASS | test_data/TD-TC-016837.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016838 |  | PASS | test_data/TD-TC-016838.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016839 |  | PASS | test_data/TD-TC-016839.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016840 |  | PASS | test_data/TD-TC-016840.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016842 |  | PASS | step 1: test_data/TD-TC-016842.step1.purchase.json; step 2: test_data/TD-TC-016842.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016843 |  | PASS | step 1: test_data/TD-TC-016843.step1.purchase.json; step 2: test_data/TD-TC-016843.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016844 |  | PASS | step 1: test_data/TD-TC-016844.step1.purchase.json; step 2: test_data/TD-TC-016844.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016845 |  | PASS | step 1: test_data/TD-TC-016845.step1.purchase.json; step 2: test_data/TD-TC-016845.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016846 |  | PASS | step 1: test_data/TD-TC-016846.step1.purchase.json; step 2: test_data/TD-TC-016846.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016847 |  | PASS | step 1: test_data/TD-TC-016847.step1.purchase.json; step 2: test_data/TD-TC-016847.step2.timeout-reversal.json; step 3: test_data/TD-TC-016847.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016848 |  | PASS | step 1: test_data/TD-TC-016848.step1.purchase.json; step 2: test_data/TD-TC-016848.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016849 |  | PASS | step 1: test_data/TD-TC-016849.step1.purchase.json; step 2: test_data/TD-TC-016849.step2.timeout-reversal.json; step 3: test_data/TD-TC-016849.step3.timeout-reversal.json; step 4: test_data/TD-TC-016849.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016850 |  | PASS | step 1: test_data/TD-TC-016850.step1.purchase.json; step 2: test_data/TD-TC-016850.step2.reversal.json; step 3: test_data/TD-TC-016850.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016851 |  | PASS | step 1: test_data/TD-TC-016851.step1.purchase.json; step 2: test_data/TD-TC-016851.step2.timeout-reversal.json; step 3: test_data/TD-TC-016851.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016852 |  | PASS | step 1: test_data/TD-TC-016852.step1.purchase.json; step 2: test_data/TD-TC-016852.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016854 |  | PASS | test_data/TD-TC-016854.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016855 |  | PASS | test_data/TD-TC-016855.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016857 |  | PASS | test_data/TD-TC-016857.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016892 |  | PASS | test_data/TD-TC-016892.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016893 |  | PASS | test_data/TD-TC-016893.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016895 |  | PASS | test_data/TD-TC-016895.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016896 |  | PASS | test_data/TD-TC-016896.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016897 |  | PASS | test_data/TD-TC-016897.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016899 |  | PASS | test_data/TD-TC-016899.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016900 |  | PASS | test_data/TD-TC-016900.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016904 |  | PASS | test_data/TD-TC-016904.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016905 |  | PASS | test_data/TD-TC-016905.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016906 |  | PASS | test_data/TD-TC-016906.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016907 |  | PASS | test_data/TD-TC-016907.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016909 |  | PASS | test_data/TD-TC-016909.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016910 |  | PASS | step 1: test_data/TD-TC-016910.step1.purchase.json; step 2: test_data/TD-TC-016910.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016911 |  | PASS | step 1: test_data/TD-TC-016911.step1.purchase.json; step 2: test_data/TD-TC-016911.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016912 |  | PASS | step 1: test_data/TD-TC-016912.step1.purchase.json; step 2: test_data/TD-TC-016912.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016913 |  | PASS | step 1: test_data/TD-TC-016913.step1.purchase.json; step 2: test_data/TD-TC-016913.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016914 |  | PASS | step 1: test_data/TD-TC-016914.step1.purchase.json; step 2: test_data/TD-TC-016914.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016915 |  | PASS | step 1: test_data/TD-TC-016915.step1.purchase.json; step 2: test_data/TD-TC-016915.step2.timeout-reversal.json; step 3: test_data/TD-TC-016915.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016916 |  | PASS | step 1: test_data/TD-TC-016916.step1.purchase.json; step 2: test_data/TD-TC-016916.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016917 |  | PASS | step 1: test_data/TD-TC-016917.step1.purchase.json; step 2: test_data/TD-TC-016917.step2.timeout-reversal.json; step 3: test_data/TD-TC-016917.step3.timeout-reversal.json; step 4: test_data/TD-TC-016917.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016918 |  | PASS | step 1: test_data/TD-TC-016918.step1.purchase.json; step 2: test_data/TD-TC-016918.step2.reversal.json; step 3: test_data/TD-TC-016918.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016919 |  | PASS | step 1: test_data/TD-TC-016919.step1.purchase.json; step 2: test_data/TD-TC-016919.step2.timeout-reversal.json; step 3: test_data/TD-TC-016919.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016920 |  | PASS | step 1: test_data/TD-TC-016920.step1.purchase.json; step 2: test_data/TD-TC-016920.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016922 |  | PASS | test_data/TD-TC-016922.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016923 |  | PASS | test_data/TD-TC-016923.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-016925 |  | PASS | test_data/TD-TC-016925.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016784 |  | PASS | test_data/TD-TC-016784.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016785 |  | PASS | test_data/TD-TC-016785.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016787 |  | PASS | test_data/TD-TC-016787.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016788 |  | PASS | test_data/TD-TC-016788.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016789 |  | PASS | test_data/TD-TC-016789.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016791 |  | PASS | test_data/TD-TC-016791.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016792 |  | PASS | test_data/TD-TC-016792.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016796 |  | PASS | test_data/TD-TC-016796.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016797 |  | PASS | test_data/TD-TC-016797.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016798 |  | PASS | test_data/TD-TC-016798.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016799 |  | PASS | test_data/TD-TC-016799.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016800 |  | PASS | test_data/TD-TC-016800.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016802 |  | PASS | test_data/TD-TC-016802.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016803 |  | PASS | test_data/TD-TC-016803.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016804 |  | PASS | step 1: test_data/TD-TC-016804.step1.purchase.json; step 2: test_data/TD-TC-016804.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016805 |  | PASS | step 1: test_data/TD-TC-016805.step1.purchase.json; step 2: test_data/TD-TC-016805.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016806 |  | PASS | step 1: test_data/TD-TC-016806.step1.purchase.json; step 2: test_data/TD-TC-016806.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016807 |  | PASS | step 1: test_data/TD-TC-016807.step1.purchase.json; step 2: test_data/TD-TC-016807.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016808 |  | PASS | step 1: test_data/TD-TC-016808.step1.purchase.json; step 2: test_data/TD-TC-016808.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016809 |  | PASS | step 1: test_data/TD-TC-016809.step1.purchase.json; step 2: test_data/TD-TC-016809.step2.timeout-reversal.json; step 3: test_data/TD-TC-016809.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016810 |  | PASS | step 1: test_data/TD-TC-016810.step1.purchase.json; step 2: test_data/TD-TC-016810.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016811 |  | PASS | step 1: test_data/TD-TC-016811.step1.purchase.json; step 2: test_data/TD-TC-016811.step2.timeout-reversal.json; step 3: test_data/TD-TC-016811.step3.timeout-reversal.json; step 4: test_data/TD-TC-016811.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016812 |  | PASS | step 1: test_data/TD-TC-016812.step1.purchase.json; step 2: test_data/TD-TC-016812.step2.reversal.json; step 3: test_data/TD-TC-016812.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016813 |  | PASS | step 1: test_data/TD-TC-016813.step1.purchase.json; step 2: test_data/TD-TC-016813.step2.timeout-reversal.json; step 3: test_data/TD-TC-016813.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016814 |  | PASS | step 1: test_data/TD-TC-016814.step1.purchase.json; step 2: test_data/TD-TC-016814.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016817 |  | PASS | test_data/TD-TC-016817.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016819 |  | PASS | test_data/TD-TC-016819.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016820 |  | PASS | test_data/TD-TC-016820.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016821 |  | PASS | test_data/TD-TC-016821.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016822 |  | PASS | test_data/TD-TC-016822.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016823 |  | PASS | test_data/TD-TC-016823.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016824 |  | PASS | test_data/TD-TC-016824.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-016858 |  | PASS | test_data/TD-TC-016858.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-016859 |  | PASS | test_data/TD-TC-016859.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-016861 |  | PASS | test_data/TD-TC-016861.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-016862 |  | PASS | test_data/TD-TC-016862.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-016863 |  | PASS | test_data/TD-TC-016863.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-016865 |  | PASS | test_data/TD-TC-016865.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-016866 |  | PASS | test_data/TD-TC-016866.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-016870 |  | PASS | test_data/TD-TC-016870.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-016871 |  | PASS | test_data/TD-TC-016871.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-016872 |  | PASS | test_data/TD-TC-016872.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-016873 |  | PASS | test_data/TD-TC-016873.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-016875 |  | PASS | test_data/TD-TC-016875.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-016876 |  | PASS | step 1: test_data/TD-TC-016876.step1.purchase.json; step 2: test_data/TD-TC-016876.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-016877 |  | PASS | step 1: test_data/TD-TC-016877.step1.purchase.json; step 2: test_data/TD-TC-016877.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-016878 |  | PASS | step 1: test_data/TD-TC-016878.step1.purchase.json; step 2: test_data/TD-TC-016878.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-016879 |  | PASS | step 1: test_data/TD-TC-016879.step1.purchase.json; step 2: test_data/TD-TC-016879.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-016880 |  | PASS | step 1: test_data/TD-TC-016880.step1.purchase.json; step 2: test_data/TD-TC-016880.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-016881 |  | PASS | step 1: test_data/TD-TC-016881.step1.purchase.json; step 2: test_data/TD-TC-016881.step2.timeout-reversal.json; step 3: test_data/TD-TC-016881.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-016882 |  | PASS | step 1: test_data/TD-TC-016882.step1.purchase.json; step 2: test_data/TD-TC-016882.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-016883 |  | PASS | step 1: test_data/TD-TC-016883.step1.purchase.json; step 2: test_data/TD-TC-016883.step2.timeout-reversal.json; step 3: test_data/TD-TC-016883.step3.timeout-reversal.json; step 4: test_data/TD-TC-016883.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-016884 |  | PASS | step 1: test_data/TD-TC-016884.step1.purchase.json; step 2: test_data/TD-TC-016884.step2.reversal.json; step 3: test_data/TD-TC-016884.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-016885 |  | PASS | step 1: test_data/TD-TC-016885.step1.purchase.json; step 2: test_data/TD-TC-016885.step2.timeout-reversal.json; step 3: test_data/TD-TC-016885.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-016886 |  | PASS | step 1: test_data/TD-TC-016886.step1.purchase.json; step 2: test_data/TD-TC-016886.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-016888 |  | PASS | test_data/TD-TC-016888.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-016889 |  | PASS | test_data/TD-TC-016889.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-016891 |  | PASS | test_data/TD-TC-016891.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016932 |  | PASS | test_data/TD-TC-016932.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016933 |  | PASS | test_data/TD-TC-016933.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016934 |  | PASS | step 1: test_data/TD-TC-016934.step1.return.json; step 2: test_data/TD-TC-016934.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016935 |  | PASS | step 1: test_data/TD-TC-016935.step1.return.json; step 2: test_data/TD-TC-016935.step2.void-return.json; step 3: test_data/TD-TC-016935.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016936 |  | PASS | step 1: test_data/TD-TC-016936.step1.return.json; step 2: test_data/TD-TC-016936.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016937 |  | PASS | test_data/TD-TC-016937.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-016944 |  | PASS | test_data/TD-TC-016944.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-016945 |  | PASS | test_data/TD-TC-016945.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-016946 |  | PASS | step 1: test_data/TD-TC-016946.step1.return.json; step 2: test_data/TD-TC-016946.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-016947 |  | PASS | step 1: test_data/TD-TC-016947.step1.return.json; step 2: test_data/TD-TC-016947.step2.void-return.json; step 3: test_data/TD-TC-016947.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-016948 |  | PASS | step 1: test_data/TD-TC-016948.step1.return.json; step 2: test_data/TD-TC-016948.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-016949 |  | PASS | test_data/TD-TC-016949.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-016966 |  | PASS | test_data/TD-TC-016966.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MAGSTRIPE | business_scenario | request | TC-016926 |  | PASS | test_data/TD-TC-016926.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MAGSTRIPE | business_scenario | request | TC-016927 |  | PASS | test_data/TD-TC-016927.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MAGSTRIPE | business_scenario | request | TC-016928 |  | PASS | step 1: test_data/TD-TC-016928.step1.return.json; step 2: test_data/TD-TC-016928.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MAGSTRIPE | business_scenario | request | TC-016929 |  | PASS | step 1: test_data/TD-TC-016929.step1.return.json; step 2: test_data/TD-TC-016929.step2.void-return.json; step 3: test_data/TD-TC-016929.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MAGSTRIPE | business_scenario | request | TC-016930 |  | PASS | step 1: test_data/TD-TC-016930.step1.return.json; step 2: test_data/TD-TC-016930.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MANUAL | business_scenario | request | TC-016938 |  | PASS | test_data/TD-TC-016938.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MANUAL | business_scenario | request | TC-016939 |  | PASS | test_data/TD-TC-016939.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MANUAL | business_scenario | request | TC-016940 |  | PASS | step 1: test_data/TD-TC-016940.step1.return.json; step 2: test_data/TD-TC-016940.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MANUAL | business_scenario | request | TC-016941 |  | PASS | step 1: test_data/TD-TC-016941.step1.return.json; step 2: test_data/TD-TC-016941.step2.void-return.json; step 3: test_data/TD-TC-016941.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MANUAL | business_scenario | request | TC-016942 |  | PASS | step 1: test_data/TD-TC-016942.step1.return.json; step 2: test_data/TD-TC-016942.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MANUAL | business_scenario | request | TC-016943 |  | PASS | test_data/TD-TC-016943.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-10B2DAA6 | BUYPASS ATL105 Bank of America/Deluxe EBT | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-10B2DAA6 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Bank of America/Deluxe EBT
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016954** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Magnetic Stripe — TC-016954 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016954.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016955** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Magnetic Stripe — TC-016955 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016955.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016956** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Magnetic Stripe — TC-016956 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016956.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-016956.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016956.step2.totals.json`
  - **TC-016957** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Magnetic Stripe — TC-016957 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016957.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016962** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-016962 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016962.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016963** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-016963 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016963.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016964** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-016964 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016964.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-016964.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016964.step2.totals.json`
  - **TC-016965** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-016965 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016965.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016950** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Magnetic Stripe — TC-016950 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016950.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016951** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Magnetic Stripe — TC-016951 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016951.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016952** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Magnetic Stripe — TC-016952 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016952.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-016952.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016952.step2.totals.json`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MANUAL** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016958** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Manual / Keyed — TC-016958 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016958.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016959** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Manual / Keyed — TC-016959 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016959.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016960** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Manual / Keyed — TC-016960 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016960.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-016960.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016960.step2.totals.json`
  - **TC-016961** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Manual / Keyed — TC-016961 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016961.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MANUAL@MCC_6051** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MANUAL@MCC_6211** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016825** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016825 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016825.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016826** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016826 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016826.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016828** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016828 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016828.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016829** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016829 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016829.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016830** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016830 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016830.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016832** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016832 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016832.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016833** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016833 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016833.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016837** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016837 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016837.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016838** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016838 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016838.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016839** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016839 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016839.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016840** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016840 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016840.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016842** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016842 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016842.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016842.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-016842.step2.reversal.json`
  - **TC-016843** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016843 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016843.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016843.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016843.step2.timeout-reversal.json`
  - **TC-016844** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016844 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016844.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016844.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-016844.step2.void.json`
  - **TC-016845** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016845 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016845.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016845.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016845.step2.timeout-reversal.json`
  - **TC-016846** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016846 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016846.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016846.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-016846.step2.split-tender.json`
  - **TC-016847** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016847 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016847.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016847.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016847.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-016847.step3.purchase.json`
  - **TC-016848** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016848 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016848.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016848.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016848.step2.timeout-reversal.json`
  - **TC-016849** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016849 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016849.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016849.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016849.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016849.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016849.step4.timeout-reversal.json`
  - **TC-016850** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016850 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016850.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016850.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-016850.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016850.step3.totals.json`
  - **TC-016851** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016851 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016851.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016851.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016851.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016851.step3.totals.json`
  - **TC-016852** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016852 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016852.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016852.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016852.step2.totals.json`
  - **TC-016854** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016854 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016854.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016855** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016855 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016855.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016857** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-016857 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016857.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016892** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016892 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016892.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016893** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016893 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016893.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016895** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016895 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016895.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016896** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016896 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016896.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016897** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016897 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016897.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016899** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016899 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016899.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016900** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016900 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016900.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016904** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016904 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016904.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016905** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016905 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016905.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016906** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016906 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016906.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016907** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016907 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016907.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016909** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016909 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016909.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016910** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016910 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016910.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016910.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-016910.step2.reversal.json`
  - **TC-016911** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016911 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016911.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016911.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016911.step2.timeout-reversal.json`
  - **TC-016912** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016912 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016912.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016912.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-016912.step2.void.json`
  - **TC-016913** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016913 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016913.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016913.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016913.step2.timeout-reversal.json`
  - **TC-016914** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016914 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016914.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016914.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-016914.step2.split-tender.json`
  - **TC-016915** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016915 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016915.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016915.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016915.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-016915.step3.purchase.json`
  - **TC-016916** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016916 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016916.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016916.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016916.step2.timeout-reversal.json`
  - **TC-016917** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016917 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016917.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016917.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016917.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016917.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016917.step4.timeout-reversal.json`
  - **TC-016918** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016918 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016918.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016918.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-016918.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016918.step3.totals.json`
  - **TC-016919** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016919 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016919.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016919.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016919.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016919.step3.totals.json`
  - **TC-016920** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016920 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016920.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016920.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016920.step2.totals.json`
  - **TC-016922** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016922 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016922.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016923** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016923 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016923.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016925** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-016925 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016925.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016784** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016784 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016784.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016785** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016785 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016785.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016787** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016787 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016787.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016788** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016788 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016788.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016789** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016789 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016789.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016791** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016791 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016791.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016792** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016792 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016792.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016796** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016796 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016796.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016797** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016797 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016797.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016798** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016798 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016798.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016799** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016799 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016799.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016800** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016800 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016800.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016802** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016802 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016802.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016803** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016803 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016803.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016804** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016804 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016804.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016804.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-016804.step2.reversal.json`
  - **TC-016805** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016805 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016805.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016805.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016805.step2.timeout-reversal.json`
  - **TC-016806** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016806 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016806.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016806.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-016806.step2.void.json`
  - **TC-016807** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016807 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016807.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016807.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016807.step2.timeout-reversal.json`
  - **TC-016808** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016808 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016808.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016808.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-016808.step2.split-tender.json`
  - **TC-016809** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016809 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016809.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016809.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016809.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-016809.step3.purchase.json`
  - **TC-016810** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016810 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016810.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016810.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016810.step2.timeout-reversal.json`
  - **TC-016811** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016811 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016811.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016811.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016811.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016811.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016811.step4.timeout-reversal.json`
  - **TC-016812** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016812 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016812.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016812.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-016812.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016812.step3.totals.json`
  - **TC-016813** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016813 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016813.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016813.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016813.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016813.step3.totals.json`
  - **TC-016814** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016814 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016814.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016814.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016814.step2.totals.json`
  - **TC-016817** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016817 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016817.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016819** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016819 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016819.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016820** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016820 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016820.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016821** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016821 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016821.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016822** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016822 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016822.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016823** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016823 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016823.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016824** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-016824 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016824.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016858** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed — TC-016858 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016858.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016859** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed — TC-016859 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016859.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016861** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed — TC-016861 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016861.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016862** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed — TC-016862 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016862.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016863** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed — TC-016863 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016863.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016865** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed — TC-016865 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016865.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016866** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed — TC-016866 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016866.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016870** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed — TC-016870 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016870.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016871** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed — TC-016871 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016871.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016872** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed — TC-016872 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016872.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016873** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed — TC-016873 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016873.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016875** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed — TC-016875 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016875.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016876** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed — TC-016876 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016876.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016876.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-016876.step2.reversal.json`
  - **TC-016877** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed — TC-016877 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016877.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016877.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016877.step2.timeout-reversal.json`
  - **TC-016878** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed — TC-016878 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016878.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016878.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-016878.step2.void.json`
  - **TC-016879** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed — TC-016879 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016879.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016879.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016879.step2.timeout-reversal.json`
  - **TC-016880** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed — TC-016880 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016880.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016880.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-016880.step2.split-tender.json`
  - **TC-016881** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed — TC-016881 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016881.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016881.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016881.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-016881.step3.purchase.json`
  - **TC-016882** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed — TC-016882 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016882.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016882.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016882.step2.timeout-reversal.json`
  - **TC-016883** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed — TC-016883 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016883.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016883.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016883.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016883.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016883.step4.timeout-reversal.json`
  - **TC-016884** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed — TC-016884 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016884.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016884.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-016884.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016884.step3.totals.json`
  - **TC-016885** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed — TC-016885 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016885.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016885.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016885.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016885.step3.totals.json`
  - **TC-016886** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed — TC-016886 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016886.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016886.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016886.step2.totals.json`
  - **TC-016888** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed — TC-016888 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016888.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016889** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed — TC-016889 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016889.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016891** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed — TC-016891 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016891.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016932** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Magnetic Stripe — TC-016932 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016932.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016933** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Magnetic Stripe — TC-016933 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016933.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016934** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Magnetic Stripe — TC-016934 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016934.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016934.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016934.step2.void-return.json`
  - **TC-016935** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Magnetic Stripe — TC-016935 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016935.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016935.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016935.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016935.step3.totals.json`
  - **TC-016936** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Magnetic Stripe — TC-016936 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016936.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016936.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016936.step2.totals.json`
  - **TC-016937** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Magnetic Stripe — TC-016937 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016937.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016944** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device — TC-016944 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016944.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016945** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device — TC-016945 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016945.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016946** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device — TC-016946 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016946.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016946.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016946.step2.void-return.json`
  - **TC-016947** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device — TC-016947 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016947.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016947.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016947.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016947.step3.totals.json`
  - **TC-016948** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device — TC-016948 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016948.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016948.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016948.step2.totals.json`
  - **TC-016949** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device — TC-016949 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016949.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016966** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device — TC-016966 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016966.json` — 3 segments, 20 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 000000000` (deliberate_violation, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 132` (spec_derived, pNone)
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MAGSTRIPE** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016926** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Magnetic Stripe — TC-016926 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016926.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016927** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Magnetic Stripe — TC-016927 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016927.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016928** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Magnetic Stripe — TC-016928 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016928.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016928.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016928.step2.void-return.json`
  - **TC-016929** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Magnetic Stripe — TC-016929 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016929.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016929.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016929.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016929.step3.totals.json`
  - **TC-016930** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Magnetic Stripe — TC-016930 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016930.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016930.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016930.step2.totals.json`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MANUAL** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016938** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Manual / Keyed — TC-016938 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016938.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016939** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Manual / Keyed — TC-016939 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016939.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-016940** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Manual / Keyed — TC-016940 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016940.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016940.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016940.step2.void-return.json`
  - **TC-016941** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Manual / Keyed — TC-016941 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016941.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016941.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016941.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016941.step3.totals.json`
  - **TC-016942** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Manual / Keyed — TC-016942 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016942.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016942.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016942.step2.totals.json`
  - **TC-016943** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Manual / Keyed — TC-016943 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016943.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
