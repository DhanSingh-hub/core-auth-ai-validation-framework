# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-bcb591a66c` · Filter `full-atl105` · Selection `{"network": ["BANK_OF_AMERICA_PAYPOINT"], "platform": ["BUYPASS"], "program": ["DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T13:19:25.322311+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T13:19:26.709228+00:00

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
| Total scenarios / test cases | 87 / 183 |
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
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013962 |  | PASS | test_data/TD-TC-013962.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013963 |  | PASS | test_data/TD-TC-013963.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013964 |  | PASS | test_data/TD-TC-013964.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013965 |  | PASS | test_data/TD-TC-013965.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013966 |  | PASS | step 1: test_data/TD-TC-013966.step1.auth-only.json; step 2: test_data/TD-TC-013966.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013967 |  | PASS | step 1: test_data/TD-TC-013967.step1.auth-only.json; step 2: test_data/TD-TC-013967.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013968 |  | PASS | step 1: test_data/TD-TC-013968.step1.auth-only.json; step 2: test_data/TD-TC-013968.step2.completion.json; step 3: test_data/TD-TC-013968.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013969 |  | PASS | step 1: test_data/TD-TC-013969.step1.auth-only.json; step 2: test_data/TD-TC-013969.step2.completion.json; step 3: test_data/TD-TC-013969.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013970 |  | PASS | step 1: test_data/TD-TC-013970.step1.auth-only.json; step 2: test_data/TD-TC-013970.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013971 |  | PASS | step 1: test_data/TD-TC-013971.step1.auth-only.json; step 2: test_data/TD-TC-013971.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013972 |  | PASS | step 1: test_data/TD-TC-013972.step1.auth-only.json; step 2: test_data/TD-TC-013972.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013973 |  | PASS | step 1: test_data/TD-TC-013973.step1.auth-only.json; step 2: test_data/TD-TC-013973.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013974 |  | PASS | step 1: test_data/TD-TC-013974.step1.auth-only.json; step 2: test_data/TD-TC-013974.step2.cancellation.json; step 3: test_data/TD-TC-013974.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013975 |  | PASS | step 1: test_data/TD-TC-013975.step1.auth-only.json; step 2: test_data/TD-TC-013975.step2.cancellation.json; step 3: test_data/TD-TC-013975.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013976 |  | PASS | step 1: test_data/TD-TC-013976.step1.auth-only.json; step 2: test_data/TD-TC-013976.step2.completion.json; step 3: test_data/TD-TC-013976.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013977 |  | PASS | step 1: test_data/TD-TC-013977.step1.auth-only.json; step 2: test_data/TD-TC-013977.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013978 |  | PASS | step 1: test_data/TD-TC-013978.step1.auth-only.json; step 2: test_data/TD-TC-013978.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013979 |  | PASS | test_data/TD-TC-013979.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013980 |  | PASS | test_data/TD-TC-013980.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013981 |  | PASS | test_data/TD-TC-013981.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013982 |  | PASS | test_data/TD-TC-013982.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013983 |  | PASS | test_data/TD-TC-013983.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013984 |  | PASS | step 1: test_data/TD-TC-013984.step1.auth-only.json; step 2: test_data/TD-TC-013984.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013985 |  | PASS | step 1: test_data/TD-TC-013985.step1.auth-only.json; step 2: test_data/TD-TC-013985.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013986 |  | PASS | step 1: test_data/TD-TC-013986.step1.auth-only.json; step 2: test_data/TD-TC-013986.step2.completion.json; step 3: test_data/TD-TC-013986.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013987 |  | PASS | step 1: test_data/TD-TC-013987.step1.auth-only.json; step 2: test_data/TD-TC-013987.step2.completion.json; step 3: test_data/TD-TC-013987.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013988 |  | PASS | step 1: test_data/TD-TC-013988.step1.auth-only.json; step 2: test_data/TD-TC-013988.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013989 |  | PASS | step 1: test_data/TD-TC-013989.step1.auth-only.json; step 2: test_data/TD-TC-013989.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013990 |  | PASS | step 1: test_data/TD-TC-013990.step1.auth-only.json; step 2: test_data/TD-TC-013990.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013991 |  | PASS | step 1: test_data/TD-TC-013991.step1.auth-only.json; step 2: test_data/TD-TC-013991.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013992 |  | PASS | step 1: test_data/TD-TC-013992.step1.auth-only.json; step 2: test_data/TD-TC-013992.step2.cancellation.json; step 3: test_data/TD-TC-013992.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013993 |  | PASS | step 1: test_data/TD-TC-013993.step1.auth-only.json; step 2: test_data/TD-TC-013993.step2.cancellation.json; step 3: test_data/TD-TC-013993.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013994 |  | PASS | step 1: test_data/TD-TC-013994.step1.auth-only.json; step 2: test_data/TD-TC-013994.step2.completion.json; step 3: test_data/TD-TC-013994.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013995 |  | PASS | step 1: test_data/TD-TC-013995.step1.auth-only.json; step 2: test_data/TD-TC-013995.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013996 |  | PASS | step 1: test_data/TD-TC-013996.step1.auth-only.json; step 2: test_data/TD-TC-013996.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013997 |  | PASS | test_data/TD-TC-013997.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014034 |  | PASS | test_data/TD-TC-014034.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013944 |  | PASS | test_data/TD-TC-013944.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013945 |  | PASS | test_data/TD-TC-013945.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013946 |  | PASS | test_data/TD-TC-013946.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013947 |  | PASS | test_data/TD-TC-013947.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013948 |  | PASS | step 1: test_data/TD-TC-013948.step1.auth-only.json; step 2: test_data/TD-TC-013948.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013949 |  | PASS | step 1: test_data/TD-TC-013949.step1.auth-only.json; step 2: test_data/TD-TC-013949.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013950 |  | PASS | step 1: test_data/TD-TC-013950.step1.auth-only.json; step 2: test_data/TD-TC-013950.step2.completion.json; step 3: test_data/TD-TC-013950.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013951 |  | PASS | step 1: test_data/TD-TC-013951.step1.auth-only.json; step 2: test_data/TD-TC-013951.step2.completion.json; step 3: test_data/TD-TC-013951.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013952 |  | PASS | step 1: test_data/TD-TC-013952.step1.auth-only.json; step 2: test_data/TD-TC-013952.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013953 |  | PASS | step 1: test_data/TD-TC-013953.step1.auth-only.json; step 2: test_data/TD-TC-013953.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013954 |  | PASS | step 1: test_data/TD-TC-013954.step1.auth-only.json; step 2: test_data/TD-TC-013954.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013955 |  | PASS | step 1: test_data/TD-TC-013955.step1.auth-only.json; step 2: test_data/TD-TC-013955.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013956 |  | PASS | step 1: test_data/TD-TC-013956.step1.auth-only.json; step 2: test_data/TD-TC-013956.step2.cancellation.json; step 3: test_data/TD-TC-013956.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013957 |  | PASS | step 1: test_data/TD-TC-013957.step1.auth-only.json; step 2: test_data/TD-TC-013957.step2.cancellation.json; step 3: test_data/TD-TC-013957.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013958 |  | PASS | step 1: test_data/TD-TC-013958.step1.auth-only.json; step 2: test_data/TD-TC-013958.step2.completion.json; step 3: test_data/TD-TC-013958.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013959 |  | PASS | step 1: test_data/TD-TC-013959.step1.auth-only.json; step 2: test_data/TD-TC-013959.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013960 |  | PASS | step 1: test_data/TD-TC-013960.step1.auth-only.json; step 2: test_data/TD-TC-013960.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014036 |  | PASS | test_data/TD-TC-014036.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014037 |  | PASS | test_data/TD-TC-014037.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014024 |  | PASS | test_data/TD-TC-014024.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014025 |  | PASS | test_data/TD-TC-014025.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014026 |  | PASS | test_data/TD-TC-014026.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014027 |  | PASS | step 1: test_data/TD-TC-014027.step1.balance-inquiry.json; step 2: test_data/TD-TC-014027.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014028 |  | PASS | test_data/TD-TC-014028.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-014029 |  | PASS | test_data/TD-TC-014029.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-014030 |  | PASS | test_data/TD-TC-014030.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-014031 |  | PASS | test_data/TD-TC-014031.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-014032 |  | PASS | step 1: test_data/TD-TC-014032.step1.balance-inquiry.json; step 2: test_data/TD-TC-014032.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-014033 |  | PASS | test_data/TD-TC-014033.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-014019 |  | PASS | test_data/TD-TC-014019.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-014020 |  | PASS | test_data/TD-TC-014020.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-014021 |  | PASS | test_data/TD-TC-014021.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-014022 |  | PASS | step 1: test_data/TD-TC-014022.step1.balance-inquiry.json; step 2: test_data/TD-TC-014022.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013865 |  | PASS | test_data/TD-TC-013865.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013866 |  | PASS | test_data/TD-TC-013866.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013867 |  | PASS | test_data/TD-TC-013867.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013869 |  | PASS | test_data/TD-TC-013869.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013870 |  | PASS | test_data/TD-TC-013870.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013871 |  | PASS | test_data/TD-TC-013871.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013872 |  | PASS | test_data/TD-TC-013872.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013873 |  | PASS | test_data/TD-TC-013873.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013875 |  | PASS | test_data/TD-TC-013875.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013876 |  | PASS | test_data/TD-TC-013876.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013883 |  | PASS | test_data/TD-TC-013883.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013884 |  | PASS | test_data/TD-TC-013884.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013885 |  | PASS | test_data/TD-TC-013885.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013886 |  | PASS | test_data/TD-TC-013886.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013887 |  | PASS | step 1: test_data/TD-TC-013887.step1.purchase.json; step 2: test_data/TD-TC-013887.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013888 |  | PASS | step 1: test_data/TD-TC-013888.step1.purchase.json; step 2: test_data/TD-TC-013888.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013889 |  | PASS | step 1: test_data/TD-TC-013889.step1.purchase.json; step 2: test_data/TD-TC-013889.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013890 |  | PASS | step 1: test_data/TD-TC-013890.step1.purchase.json; step 2: test_data/TD-TC-013890.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013891 |  | PASS | step 1: test_data/TD-TC-013891.step1.purchase.json; step 2: test_data/TD-TC-013891.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013892 |  | PASS | step 1: test_data/TD-TC-013892.step1.purchase.json; step 2: test_data/TD-TC-013892.step2.timeout-reversal.json; step 3: test_data/TD-TC-013892.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013893 |  | PASS | step 1: test_data/TD-TC-013893.step1.purchase.json; step 2: test_data/TD-TC-013893.step2.timeout-reversal.json; step 3: test_data/TD-TC-013893.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013894 |  | PASS | step 1: test_data/TD-TC-013894.step1.purchase.json; step 2: test_data/TD-TC-013894.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013895 |  | PASS | step 1: test_data/TD-TC-013895.step1.purchase.json; step 2: test_data/TD-TC-013895.step2.timeout-reversal.json; step 3: test_data/TD-TC-013895.step3.timeout-reversal.json; step 4: test_data/TD-TC-013895.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013896 |  | PASS | step 1: test_data/TD-TC-013896.step1.purchase.json; step 2: test_data/TD-TC-013896.step2.reversal.json; step 3: test_data/TD-TC-013896.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013897 |  | PASS | step 1: test_data/TD-TC-013897.step1.purchase.json; step 2: test_data/TD-TC-013897.step2.timeout-reversal.json; step 3: test_data/TD-TC-013897.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013898 |  | PASS | step 1: test_data/TD-TC-013898.step1.purchase.json; step 2: test_data/TD-TC-013898.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013900 |  | PASS | test_data/TD-TC-013900.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013901 |  | PASS | test_data/TD-TC-013901.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013903 |  | PASS | test_data/TD-TC-013903.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013904 |  | PASS | test_data/TD-TC-013904.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013905 |  | PASS | test_data/TD-TC-013905.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013906 |  | PASS | test_data/TD-TC-013906.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013908 |  | PASS | test_data/TD-TC-013908.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013909 |  | PASS | test_data/TD-TC-013909.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013910 |  | PASS | test_data/TD-TC-013910.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013911 |  | PASS | test_data/TD-TC-013911.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013912 |  | PASS | test_data/TD-TC-013912.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013914 |  | PASS | test_data/TD-TC-013914.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013915 |  | PASS | test_data/TD-TC-013915.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013922 |  | PASS | test_data/TD-TC-013922.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013923 |  | PASS | test_data/TD-TC-013923.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013924 |  | PASS | test_data/TD-TC-013924.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013925 |  | PASS | test_data/TD-TC-013925.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013926 |  | PASS | test_data/TD-TC-013926.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013927 |  | PASS | step 1: test_data/TD-TC-013927.step1.purchase.json; step 2: test_data/TD-TC-013927.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013928 |  | PASS | step 1: test_data/TD-TC-013928.step1.purchase.json; step 2: test_data/TD-TC-013928.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013929 |  | PASS | step 1: test_data/TD-TC-013929.step1.purchase.json; step 2: test_data/TD-TC-013929.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013930 |  | PASS | step 1: test_data/TD-TC-013930.step1.purchase.json; step 2: test_data/TD-TC-013930.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013931 |  | PASS | step 1: test_data/TD-TC-013931.step1.purchase.json; step 2: test_data/TD-TC-013931.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013932 |  | PASS | step 1: test_data/TD-TC-013932.step1.purchase.json; step 2: test_data/TD-TC-013932.step2.timeout-reversal.json; step 3: test_data/TD-TC-013932.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013933 |  | PASS | step 1: test_data/TD-TC-013933.step1.purchase.json; step 2: test_data/TD-TC-013933.step2.timeout-reversal.json; step 3: test_data/TD-TC-013933.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013934 |  | PASS | step 1: test_data/TD-TC-013934.step1.purchase.json; step 2: test_data/TD-TC-013934.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013935 |  | PASS | step 1: test_data/TD-TC-013935.step1.purchase.json; step 2: test_data/TD-TC-013935.step2.timeout-reversal.json; step 3: test_data/TD-TC-013935.step3.timeout-reversal.json; step 4: test_data/TD-TC-013935.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013936 |  | PASS | step 1: test_data/TD-TC-013936.step1.purchase.json; step 2: test_data/TD-TC-013936.step2.reversal.json; step 3: test_data/TD-TC-013936.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013937 |  | PASS | step 1: test_data/TD-TC-013937.step1.purchase.json; step 2: test_data/TD-TC-013937.step2.timeout-reversal.json; step 3: test_data/TD-TC-013937.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013938 |  | PASS | step 1: test_data/TD-TC-013938.step1.purchase.json; step 2: test_data/TD-TC-013938.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013940 |  | PASS | test_data/TD-TC-013940.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013941 |  | PASS | test_data/TD-TC-013941.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013943 |  | PASS | test_data/TD-TC-013943.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013820 |  | PASS | test_data/TD-TC-013820.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013821 |  | PASS | test_data/TD-TC-013821.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013822 |  | PASS | test_data/TD-TC-013822.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013824 |  | PASS | test_data/TD-TC-013824.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013825 |  | PASS | test_data/TD-TC-013825.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013826 |  | PASS | test_data/TD-TC-013826.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013827 |  | PASS | test_data/TD-TC-013827.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013828 |  | PASS | test_data/TD-TC-013828.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013830 |  | PASS | test_data/TD-TC-013830.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013831 |  | PASS | test_data/TD-TC-013831.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013838 |  | PASS | test_data/TD-TC-013838.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013839 |  | PASS | test_data/TD-TC-013839.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013840 |  | PASS | test_data/TD-TC-013840.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013841 |  | PASS | test_data/TD-TC-013841.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013842 |  | PASS | test_data/TD-TC-013842.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013843 |  | PASS | test_data/TD-TC-013843.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013844 |  | PASS | test_data/TD-TC-013844.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013845 |  | PASS | step 1: test_data/TD-TC-013845.step1.purchase.json; step 2: test_data/TD-TC-013845.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013846 |  | PASS | step 1: test_data/TD-TC-013846.step1.purchase.json; step 2: test_data/TD-TC-013846.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013847 |  | PASS | step 1: test_data/TD-TC-013847.step1.purchase.json; step 2: test_data/TD-TC-013847.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013848 |  | PASS | step 1: test_data/TD-TC-013848.step1.purchase.json; step 2: test_data/TD-TC-013848.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013849 |  | PASS | step 1: test_data/TD-TC-013849.step1.purchase.json; step 2: test_data/TD-TC-013849.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013850 |  | PASS | step 1: test_data/TD-TC-013850.step1.purchase.json; step 2: test_data/TD-TC-013850.step2.timeout-reversal.json; step 3: test_data/TD-TC-013850.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013851 |  | PASS | step 1: test_data/TD-TC-013851.step1.purchase.json; step 2: test_data/TD-TC-013851.step2.timeout-reversal.json; step 3: test_data/TD-TC-013851.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013852 |  | PASS | step 1: test_data/TD-TC-013852.step1.purchase.json; step 2: test_data/TD-TC-013852.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013853 |  | PASS | step 1: test_data/TD-TC-013853.step1.purchase.json; step 2: test_data/TD-TC-013853.step2.timeout-reversal.json; step 3: test_data/TD-TC-013853.step3.timeout-reversal.json; step 4: test_data/TD-TC-013853.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013854 |  | PASS | step 1: test_data/TD-TC-013854.step1.purchase.json; step 2: test_data/TD-TC-013854.step2.reversal.json; step 3: test_data/TD-TC-013854.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013855 |  | PASS | step 1: test_data/TD-TC-013855.step1.purchase.json; step 2: test_data/TD-TC-013855.step2.timeout-reversal.json; step 3: test_data/TD-TC-013855.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013856 |  | PASS | step 1: test_data/TD-TC-013856.step1.purchase.json; step 2: test_data/TD-TC-013856.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013859 |  | PASS | test_data/TD-TC-013859.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013861 |  | PASS | test_data/TD-TC-013861.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013862 |  | PASS | test_data/TD-TC-013862.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013863 |  | PASS | test_data/TD-TC-013863.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-013864 |  | PASS | test_data/TD-TC-013864.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014005 |  | PASS | test_data/TD-TC-014005.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014006 |  | PASS | test_data/TD-TC-014006.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014007 |  | PASS | test_data/TD-TC-014007.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014008 |  | PASS | step 1: test_data/TD-TC-014008.step1.return.json; step 2: test_data/TD-TC-014008.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014009 |  | PASS | step 1: test_data/TD-TC-014009.step1.return.json; step 2: test_data/TD-TC-014009.step2.void-return.json; step 3: test_data/TD-TC-014009.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014010 |  | PASS | step 1: test_data/TD-TC-014010.step1.return.json; step 2: test_data/TD-TC-014010.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014011 |  | PASS | test_data/TD-TC-014011.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014012 |  | PASS | test_data/TD-TC-014012.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014013 |  | PASS | test_data/TD-TC-014013.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014014 |  | PASS | test_data/TD-TC-014014.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014015 |  | PASS | step 1: test_data/TD-TC-014015.step1.return.json; step 2: test_data/TD-TC-014015.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014016 |  | PASS | step 1: test_data/TD-TC-014016.step1.return.json; step 2: test_data/TD-TC-014016.step2.void-return.json; step 3: test_data/TD-TC-014016.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014017 |  | PASS | step 1: test_data/TD-TC-014017.step1.return.json; step 2: test_data/TD-TC-014017.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014018 |  | PASS | test_data/TD-TC-014018.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-013998 |  | PASS | test_data/TD-TC-013998.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-013999 |  | PASS | test_data/TD-TC-013999.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-014000 |  | PASS | test_data/TD-TC-014000.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-014001 |  | PASS | step 1: test_data/TD-TC-014001.step1.return.json; step 2: test_data/TD-TC-014001.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-014002 |  | PASS | step 1: test_data/TD-TC-014002.step1.return.json; step 2: test_data/TD-TC-014002.step2.void-return.json; step 3: test_data/TD-TC-014002.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-014003 |  | PASS | step 1: test_data/TD-TC-014003.step1.return.json; step 2: test_data/TD-TC-014003.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-87475E39 | BUYPASS ATL105 Bank of America PayPoint Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-87475E39 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Bank of America PayPoint Debit
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013962** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-013962 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013962.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013963** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-013963 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013963.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013964** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-013964 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013964.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013965** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-013965 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013965.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013966** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-013966 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013966.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013966.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013966.step2.cancellation.json`
  - **TC-013967** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-013967 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013967.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013967.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013967.step2.completion.json`
  - **TC-013968** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-013968 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013968.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013968.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013968.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-013968.step3.reversal.json`
  - **TC-013969** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-013969 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013969.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013969.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013969.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013969.step3.timeout-reversal.json`
  - **TC-013970** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-013970 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013970.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013970.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013970.step2.completion.json`
  - **TC-013971** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-013971 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013971.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013971.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013971.step2.completion.json`
  - **TC-013972** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-013972 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013972.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013972.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013972.step2.cancellation.json`
  - **TC-013973** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-013973 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013973.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013973.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-013973.step2.split-tender.json`
  - **TC-013974** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-013974 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013974.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013974.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013974.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-013974.step3.cancellation.json`
  - **TC-013975** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-013975 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013975.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013975.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013975.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013975.step3.totals.json`
  - **TC-013976** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-013976 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013976.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013976.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013976.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013976.step3.totals.json`
  - **TC-013977** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-013977 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013977.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013977.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013977.step2.totals.json`
  - **TC-013978** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-013978 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013978.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013978.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013978.step2.completion.json`
  - **TC-013979** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Magnetic Stripe — TC-013979 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013979.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013980** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-013980 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013980.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013981** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-013981 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013981.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013982** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-013982 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013982.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013983** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-013983 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013983.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013984** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-013984 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013984.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013984.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013984.step2.cancellation.json`
  - **TC-013985** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-013985 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013985.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013985.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013985.step2.completion.json`
  - **TC-013986** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-013986 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013986.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013986.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013986.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-013986.step3.reversal.json`
  - **TC-013987** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-013987 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013987.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013987.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013987.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013987.step3.timeout-reversal.json`
  - **TC-013988** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-013988 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013988.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013988.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013988.step2.completion.json`
  - **TC-013989** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-013989 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013989.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013989.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013989.step2.completion.json`
  - **TC-013990** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-013990 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013990.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013990.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013990.step2.cancellation.json`
  - **TC-013991** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-013991 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013991.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013991.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-013991.step2.split-tender.json`
  - **TC-013992** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-013992 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013992.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013992.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013992.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-013992.step3.cancellation.json`
  - **TC-013993** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-013993 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013993.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013993.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013993.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013993.step3.totals.json`
  - **TC-013994** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-013994 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013994.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013994.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013994.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013994.step3.totals.json`
  - **TC-013995** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-013995 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013995.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013995.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013995.step2.totals.json`
  - **TC-013996** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-013996 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013996.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013996.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013996.step2.completion.json`
  - **TC-013997** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-013997 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013997.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014034** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Mobile Commerce Device — TC-014034 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014034.json` — 3 segments, 21 elements (8 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = ` (deliberate_violation, pNone); `100.SegmentLength = 141` (spec_derived, pNone)
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013944** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Magnetic Stripe — TC-013944 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013944.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013945** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Magnetic Stripe — TC-013945 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013945.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013946** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Magnetic Stripe — TC-013946 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013946.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013947** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Magnetic Stripe — TC-013947 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013947.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013948** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Magnetic Stripe — TC-013948 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013948.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013948.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013948.step2.cancellation.json`
  - **TC-013949** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Magnetic Stripe — TC-013949 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013949.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013949.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013949.step2.completion.json`
  - **TC-013950** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Magnetic Stripe — TC-013950 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013950.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013950.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013950.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-013950.step3.reversal.json`
  - **TC-013951** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Magnetic Stripe — TC-013951 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013951.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013951.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013951.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013951.step3.timeout-reversal.json`
  - **TC-013952** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Magnetic Stripe — TC-013952 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013952.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013952.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013952.step2.completion.json`
  - **TC-013953** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Magnetic Stripe — TC-013953 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013953.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013953.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013953.step2.completion.json`
  - **TC-013954** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Magnetic Stripe — TC-013954 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013954.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013954.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013954.step2.cancellation.json`
  - **TC-013955** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Magnetic Stripe — TC-013955 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013955.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013955.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-013955.step2.split-tender.json`
  - **TC-013956** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Magnetic Stripe — TC-013956 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013956.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013956.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013956.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-013956.step3.cancellation.json`
  - **TC-013957** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Magnetic Stripe — TC-013957 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013957.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013957.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-013957.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013957.step3.totals.json`
  - **TC-013958** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Magnetic Stripe — TC-013958 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013958.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013958.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013958.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013958.step3.totals.json`
  - **TC-013959** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Magnetic Stripe — TC-013959 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013959.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013959.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013959.step2.totals.json`
  - **TC-013960** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Magnetic Stripe — TC-013960 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013960.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013960.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013960.step2.completion.json`
  - **TC-014036** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Magnetic Stripe — TC-014036 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014036.json` — 3 segments, 21 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.AccountNumber = AAAAAAAAAAAAAAAAAAAAAAAAA` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone)
  - **TC-014037** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Magnetic Stripe — TC-014037 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014037.json` — 3 segments, 21 elements (8 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 132` (spec_derived, pNone)
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014024** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Contactless Magnetic Stripe — TC-014024 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014024.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014025** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Contactless Magnetic Stripe — TC-014025 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014025.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014026** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Contactless Magnetic Stripe — TC-014026 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014026.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014027** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Contactless Magnetic Stripe — TC-014027 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014027.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-014027.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014027.step2.totals.json`
  - **TC-014028** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Contactless Magnetic Stripe — TC-014028 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014028.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014029** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-014029 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014029.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014030** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-014030 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014030.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014031** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-014031 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014031.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014032** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-014032 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014032.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-014032.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014032.step2.totals.json`
  - **TC-014033** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-014033 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014033.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014019** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Magnetic Stripe — TC-014019 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014019.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014020** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Magnetic Stripe — TC-014020 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014020.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014021** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Magnetic Stripe — TC-014021 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014021.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014022** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Magnetic Stripe — TC-014022 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014022.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-014022.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014022.step2.totals.json`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013865** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013865 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013865.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013866** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013866 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013866.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013867** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013867 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013867.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013869** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013869 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013869.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013870** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013870 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013870.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013871** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013871 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013871.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013872** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013872 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013872.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013873** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013873 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013873.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013875** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013875 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013875.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013876** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013876 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013876.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013883** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013883 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013883.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013884** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013884 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013884.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013885** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013885 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013885.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013886** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013886 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013886.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013887** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013887 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013887.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013887.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-013887.step2.reversal.json`
  - **TC-013888** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013888 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013888.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013888.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013888.step2.timeout-reversal.json`
  - **TC-013889** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013889 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013889.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013889.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-013889.step2.void.json`
  - **TC-013890** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013890 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013890.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013890.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013890.step2.timeout-reversal.json`
  - **TC-013891** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013891 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013891.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013891.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-013891.step2.split-tender.json`
  - **TC-013892** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013892 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013892.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013892.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013892.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013892.step3.timeout-reversal.json`
  - **TC-013893** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013893 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013893.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013893.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013893.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-013893.step3.purchase.json`
  - **TC-013894** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013894 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013894.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013894.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013894.step2.timeout-reversal.json`
  - **TC-013895** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013895 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013895.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013895.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013895.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013895.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013895.step4.timeout-reversal.json`
  - **TC-013896** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013896 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013896.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013896.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-013896.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013896.step3.totals.json`
  - **TC-013897** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013897 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013897.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013897.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013897.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013897.step3.totals.json`
  - **TC-013898** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013898 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013898.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013898.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013898.step2.totals.json`
  - **TC-013900** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013900 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013900.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013901** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013901 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013901.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013903** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe — TC-013903 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013903.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013904** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013904 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013904.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013905** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013905 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013905.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013906** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013906 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013906.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013908** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013908 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013908.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013909** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013909 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013909.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013910** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013910 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013910.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013911** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013911 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013911.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013912** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013912 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013912.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013914** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013914 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013914.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013915** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013915 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013915.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013922** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013922 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013922.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013923** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013923 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013923.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013924** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013924 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013924.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013925** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013925 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013925.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013926** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013926 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013926.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013927** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013927 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013927.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013927.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-013927.step2.reversal.json`
  - **TC-013928** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013928 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013928.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013928.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013928.step2.timeout-reversal.json`
  - **TC-013929** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013929 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013929.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013929.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-013929.step2.void.json`
  - **TC-013930** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013930 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013930.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013930.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013930.step2.timeout-reversal.json`
  - **TC-013931** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013931 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013931.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013931.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-013931.step2.split-tender.json`
  - **TC-013932** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013932 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013932.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013932.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013932.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013932.step3.timeout-reversal.json`
  - **TC-013933** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013933 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013933.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013933.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013933.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-013933.step3.purchase.json`
  - **TC-013934** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013934 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013934.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013934.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013934.step2.timeout-reversal.json`
  - **TC-013935** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013935 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013935.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013935.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013935.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013935.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013935.step4.timeout-reversal.json`
  - **TC-013936** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013936 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013936.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013936.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-013936.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013936.step3.totals.json`
  - **TC-013937** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013937 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013937.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013937.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013937.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013937.step3.totals.json`
  - **TC-013938** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013938 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013938.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013938.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013938.step2.totals.json`
  - **TC-013940** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013940 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013940.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013941** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013941 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013941.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013943** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-013943 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013943.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_5542** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013820** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013820 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013820.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013821** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013821 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013821.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013822** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013822 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013822.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013824** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013824 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013824.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013825** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013825 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013825.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013826** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013826 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013826.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013827** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013827 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013827.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013828** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013828 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013828.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013830** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013830 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013830.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013831** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013831 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013831.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013838** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013838 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013838.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013839** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013839 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013839.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013840** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013840 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013840.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013841** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013841 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013841.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013842** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013842 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013842.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013843** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013843 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013843.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013844** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013844 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013844.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013845** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013845 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013845.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013845.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-013845.step2.reversal.json`
  - **TC-013846** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013846 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013846.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013846.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013846.step2.timeout-reversal.json`
  - **TC-013847** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013847 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013847.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013847.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-013847.step2.void.json`
  - **TC-013848** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013848 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013848.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013848.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013848.step2.timeout-reversal.json`
  - **TC-013849** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013849 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013849.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013849.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-013849.step2.split-tender.json`
  - **TC-013850** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013850 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013850.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013850.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013850.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013850.step3.timeout-reversal.json`
  - **TC-013851** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013851 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013851.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013851.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013851.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-013851.step3.purchase.json`
  - **TC-013852** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013852 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013852.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013852.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013852.step2.timeout-reversal.json`
  - **TC-013853** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013853 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013853.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013853.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013853.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013853.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013853.step4.timeout-reversal.json`
  - **TC-013854** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013854 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013854.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013854.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-013854.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013854.step3.totals.json`
  - **TC-013855** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013855 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013855.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013855.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013855.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013855.step3.totals.json`
  - **TC-013856** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013856 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013856.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013856.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013856.step2.totals.json`
  - **TC-013859** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013859 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013859.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013861** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013861 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013861.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013862** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013862 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013862.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013863** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013863 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013863.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013864** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe — TC-013864 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013864.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014005** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Magnetic Stripe — TC-014005 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014005.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014006** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Magnetic Stripe — TC-014006 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014006.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014007** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Magnetic Stripe — TC-014007 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014007.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014008** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Magnetic Stripe — TC-014008 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014008.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014008.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-014008.step2.void-return.json`
  - **TC-014009** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Magnetic Stripe — TC-014009 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014009.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014009.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-014009.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014009.step3.totals.json`
  - **TC-014010** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Magnetic Stripe — TC-014010 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014010.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014010.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014010.step2.totals.json`
  - **TC-014011** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Magnetic Stripe — TC-014011 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014011.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014012** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014012 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014012.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014013** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014013 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014013.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014014** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014014 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014014.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014015** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014015 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014015.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014015.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-014015.step2.void-return.json`
  - **TC-014016** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014016 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014016.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014016.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-014016.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014016.step3.totals.json`
  - **TC-014017** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014017 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014017.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014017.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014017.step2.totals.json`
  - **TC-014018** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014018 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014018.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013998** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Magnetic Stripe — TC-013998 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013998.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013999** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Magnetic Stripe — TC-013999 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013999.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014000** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Magnetic Stripe — TC-014000 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014000.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014001** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Magnetic Stripe — TC-014001 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014001.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014001.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-014001.step2.void-return.json`
  - **TC-014002** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Magnetic Stripe — TC-014002 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014002.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014002.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-014002.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014002.step3.totals.json`
  - **TC-014003** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Magnetic Stripe — TC-014003 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014003.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014003.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014003.step2.totals.json`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_PAYPOINT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America PayPoint Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
