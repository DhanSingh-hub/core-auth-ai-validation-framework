# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-fae21512b7` · Filter `full-atl105` · Selection `{"network": ["INTERLINK"], "platform": ["BUYPASS"], "program": ["DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T14:24:39.106934+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T14:24:41.568920+00:00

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
| Total scenarios / test cases | 174 / 398 |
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
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016011 |  | PASS | test_data/TD-TC-016011.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016012 |  | PASS | test_data/TD-TC-016012.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016013 |  | PASS | test_data/TD-TC-016013.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016014 |  | PASS | test_data/TD-TC-016014.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016015 |  | PASS | test_data/TD-TC-016015.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016016 |  | PASS | step 1: test_data/TD-TC-016016.step1.auth-only.json; step 2: test_data/TD-TC-016016.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016017 |  | PASS | step 1: test_data/TD-TC-016017.step1.auth-only.json; step 2: test_data/TD-TC-016017.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016018 |  | PASS | step 1: test_data/TD-TC-016018.step1.auth-only.json; step 2: test_data/TD-TC-016018.step2.completion.json; step 3: test_data/TD-TC-016018.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016019 |  | PASS | step 1: test_data/TD-TC-016019.step1.auth-only.json; step 2: test_data/TD-TC-016019.step2.completion.json; step 3: test_data/TD-TC-016019.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016020 |  | PASS | step 1: test_data/TD-TC-016020.step1.auth-only.json; step 2: test_data/TD-TC-016020.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016021 |  | PASS | step 1: test_data/TD-TC-016021.step1.auth-only.json; step 2: test_data/TD-TC-016021.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016022 |  | PASS | step 1: test_data/TD-TC-016022.step1.auth-only.json; step 2: test_data/TD-TC-016022.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016023 |  | PASS | step 1: test_data/TD-TC-016023.step1.auth-only.json; step 2: test_data/TD-TC-016023.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016024 |  | PASS | step 1: test_data/TD-TC-016024.step1.auth-only.json; step 2: test_data/TD-TC-016024.step2.cancellation.json; step 3: test_data/TD-TC-016024.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016025 |  | PASS | step 1: test_data/TD-TC-016025.step1.auth-only.json; step 2: test_data/TD-TC-016025.step2.cancellation.json; step 3: test_data/TD-TC-016025.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016026 |  | PASS | step 1: test_data/TD-TC-016026.step1.auth-only.json; step 2: test_data/TD-TC-016026.step2.completion.json; step 3: test_data/TD-TC-016026.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016027 |  | PASS | step 1: test_data/TD-TC-016027.step1.auth-only.json; step 2: test_data/TD-TC-016027.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016028 |  | PASS | step 1: test_data/TD-TC-016028.step1.auth-only.json; step 2: test_data/TD-TC-016028.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016029 |  | PASS | test_data/TD-TC-016029.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016049 |  | PASS | test_data/TD-TC-016049.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016050 |  | PASS | test_data/TD-TC-016050.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016051 |  | PASS | test_data/TD-TC-016051.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016052 |  | PASS | test_data/TD-TC-016052.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016053 |  | PASS | test_data/TD-TC-016053.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016054 |  | PASS | step 1: test_data/TD-TC-016054.step1.auth-only.json; step 2: test_data/TD-TC-016054.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016055 |  | PASS | step 1: test_data/TD-TC-016055.step1.auth-only.json; step 2: test_data/TD-TC-016055.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016056 |  | PASS | step 1: test_data/TD-TC-016056.step1.auth-only.json; step 2: test_data/TD-TC-016056.step2.completion.json; step 3: test_data/TD-TC-016056.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016057 |  | PASS | step 1: test_data/TD-TC-016057.step1.auth-only.json; step 2: test_data/TD-TC-016057.step2.completion.json; step 3: test_data/TD-TC-016057.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016058 |  | PASS | step 1: test_data/TD-TC-016058.step1.auth-only.json; step 2: test_data/TD-TC-016058.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016059 |  | PASS | step 1: test_data/TD-TC-016059.step1.auth-only.json; step 2: test_data/TD-TC-016059.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016060 |  | PASS | step 1: test_data/TD-TC-016060.step1.auth-only.json; step 2: test_data/TD-TC-016060.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016061 |  | PASS | step 1: test_data/TD-TC-016061.step1.auth-only.json; step 2: test_data/TD-TC-016061.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016062 |  | PASS | step 1: test_data/TD-TC-016062.step1.auth-only.json; step 2: test_data/TD-TC-016062.step2.cancellation.json; step 3: test_data/TD-TC-016062.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016063 |  | PASS | step 1: test_data/TD-TC-016063.step1.auth-only.json; step 2: test_data/TD-TC-016063.step2.cancellation.json; step 3: test_data/TD-TC-016063.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016064 |  | PASS | step 1: test_data/TD-TC-016064.step1.auth-only.json; step 2: test_data/TD-TC-016064.step2.completion.json; step 3: test_data/TD-TC-016064.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016065 |  | PASS | step 1: test_data/TD-TC-016065.step1.auth-only.json; step 2: test_data/TD-TC-016065.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016066 |  | PASS | step 1: test_data/TD-TC-016066.step1.auth-only.json; step 2: test_data/TD-TC-016066.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-016067 |  | PASS | test_data/TD-TC-016067.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-015948 |  | PASS | test_data/TD-TC-015948.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-015949 |  | PASS | test_data/TD-TC-015949.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-015950 |  | PASS | test_data/TD-TC-015950.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-015951 |  | PASS | test_data/TD-TC-015951.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-015952 |  | PASS | test_data/TD-TC-015952.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-015953 |  | PASS | step 1: test_data/TD-TC-015953.step1.auth-only.json; step 2: test_data/TD-TC-015953.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-015954 |  | PASS | step 1: test_data/TD-TC-015954.step1.auth-only.json; step 2: test_data/TD-TC-015954.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-015955 |  | PASS | step 1: test_data/TD-TC-015955.step1.auth-only.json; step 2: test_data/TD-TC-015955.step2.completion.json; step 3: test_data/TD-TC-015955.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-015956 |  | PASS | step 1: test_data/TD-TC-015956.step1.auth-only.json; step 2: test_data/TD-TC-015956.step2.completion.json; step 3: test_data/TD-TC-015956.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-015957 |  | PASS | step 1: test_data/TD-TC-015957.step1.auth-only.json; step 2: test_data/TD-TC-015957.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-015958 |  | PASS | step 1: test_data/TD-TC-015958.step1.auth-only.json; step 2: test_data/TD-TC-015958.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-015959 |  | PASS | step 1: test_data/TD-TC-015959.step1.auth-only.json; step 2: test_data/TD-TC-015959.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-015960 |  | PASS | step 1: test_data/TD-TC-015960.step1.auth-only.json; step 2: test_data/TD-TC-015960.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-015961 |  | PASS | step 1: test_data/TD-TC-015961.step1.auth-only.json; step 2: test_data/TD-TC-015961.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-015962 |  | PASS | step 1: test_data/TD-TC-015962.step1.auth-only.json; step 2: test_data/TD-TC-015962.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-015963 |  | PASS | step 1: test_data/TD-TC-015963.step1.auth-only.json; step 2: test_data/TD-TC-015963.step2.cancellation.json; step 3: test_data/TD-TC-015963.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-015964 |  | PASS | step 1: test_data/TD-TC-015964.step1.auth-only.json; step 2: test_data/TD-TC-015964.step2.cancellation.json; step 3: test_data/TD-TC-015964.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-015965 |  | PASS | step 1: test_data/TD-TC-015965.step1.auth-only.json; step 2: test_data/TD-TC-015965.step2.completion.json; step 3: test_data/TD-TC-015965.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-015966 |  | PASS | step 1: test_data/TD-TC-015966.step1.auth-only.json; step 2: test_data/TD-TC-015966.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-015967 |  | PASS | test_data/TD-TC-015967.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-015968 |  | PASS | step 1: test_data/TD-TC-015968.step1.auth-only.json; step 2: test_data/TD-TC-015968.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-016154 |  | PASS | test_data/TD-TC-016154.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-015970 |  | PASS | test_data/TD-TC-015970.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-015971 |  | PASS | test_data/TD-TC-015971.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-015972 |  | PASS | test_data/TD-TC-015972.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-015973 |  | PASS | test_data/TD-TC-015973.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-015974 |  | PASS | test_data/TD-TC-015974.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-015975 |  | PASS | step 1: test_data/TD-TC-015975.step1.auth-only.json; step 2: test_data/TD-TC-015975.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-015976 |  | PASS | step 1: test_data/TD-TC-015976.step1.auth-only.json; step 2: test_data/TD-TC-015976.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-015977 |  | PASS | step 1: test_data/TD-TC-015977.step1.auth-only.json; step 2: test_data/TD-TC-015977.step2.completion.json; step 3: test_data/TD-TC-015977.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-015978 |  | PASS | step 1: test_data/TD-TC-015978.step1.auth-only.json; step 2: test_data/TD-TC-015978.step2.completion.json; step 3: test_data/TD-TC-015978.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-015979 |  | PASS | step 1: test_data/TD-TC-015979.step1.auth-only.json; step 2: test_data/TD-TC-015979.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-015980 |  | PASS | step 1: test_data/TD-TC-015980.step1.auth-only.json; step 2: test_data/TD-TC-015980.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-015981 |  | PASS | step 1: test_data/TD-TC-015981.step1.auth-only.json; step 2: test_data/TD-TC-015981.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-015982 |  | PASS | step 1: test_data/TD-TC-015982.step1.auth-only.json; step 2: test_data/TD-TC-015982.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-015983 |  | PASS | step 1: test_data/TD-TC-015983.step1.auth-only.json; step 2: test_data/TD-TC-015983.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-015984 |  | PASS | step 1: test_data/TD-TC-015984.step1.auth-only.json; step 2: test_data/TD-TC-015984.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-015985 |  | PASS | step 1: test_data/TD-TC-015985.step1.auth-only.json; step 2: test_data/TD-TC-015985.step2.cancellation.json; step 3: test_data/TD-TC-015985.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-015986 |  | PASS | step 1: test_data/TD-TC-015986.step1.auth-only.json; step 2: test_data/TD-TC-015986.step2.cancellation.json; step 3: test_data/TD-TC-015986.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-015987 |  | PASS | step 1: test_data/TD-TC-015987.step1.auth-only.json; step 2: test_data/TD-TC-015987.step2.completion.json; step 3: test_data/TD-TC-015987.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-015988 |  | PASS | step 1: test_data/TD-TC-015988.step1.auth-only.json; step 2: test_data/TD-TC-015988.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-015989 |  | PASS | test_data/TD-TC-015989.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-015990 |  | PASS | step 1: test_data/TD-TC-015990.step1.auth-only.json; step 2: test_data/TD-TC-015990.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-016144 |  | PASS | test_data/TD-TC-016144.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-016152 |  | PASS | test_data/TD-TC-016152.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-016030 |  | PASS | test_data/TD-TC-016030.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-016031 |  | PASS | test_data/TD-TC-016031.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-016032 |  | PASS | test_data/TD-TC-016032.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-016033 |  | PASS | test_data/TD-TC-016033.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-016034 |  | PASS | test_data/TD-TC-016034.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-016035 |  | PASS | step 1: test_data/TD-TC-016035.step1.auth-only.json; step 2: test_data/TD-TC-016035.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-016036 |  | PASS | step 1: test_data/TD-TC-016036.step1.auth-only.json; step 2: test_data/TD-TC-016036.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-016037 |  | PASS | step 1: test_data/TD-TC-016037.step1.auth-only.json; step 2: test_data/TD-TC-016037.step2.completion.json; step 3: test_data/TD-TC-016037.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-016038 |  | PASS | step 1: test_data/TD-TC-016038.step1.auth-only.json; step 2: test_data/TD-TC-016038.step2.completion.json; step 3: test_data/TD-TC-016038.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-016039 |  | PASS | step 1: test_data/TD-TC-016039.step1.auth-only.json; step 2: test_data/TD-TC-016039.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-016040 |  | PASS | step 1: test_data/TD-TC-016040.step1.auth-only.json; step 2: test_data/TD-TC-016040.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-016041 |  | PASS | step 1: test_data/TD-TC-016041.step1.auth-only.json; step 2: test_data/TD-TC-016041.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-016042 |  | PASS | step 1: test_data/TD-TC-016042.step1.auth-only.json; step 2: test_data/TD-TC-016042.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-016043 |  | PASS | step 1: test_data/TD-TC-016043.step1.auth-only.json; step 2: test_data/TD-TC-016043.step2.cancellation.json; step 3: test_data/TD-TC-016043.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-016044 |  | PASS | step 1: test_data/TD-TC-016044.step1.auth-only.json; step 2: test_data/TD-TC-016044.step2.cancellation.json; step 3: test_data/TD-TC-016044.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-016045 |  | PASS | step 1: test_data/TD-TC-016045.step1.auth-only.json; step 2: test_data/TD-TC-016045.step2.completion.json; step 3: test_data/TD-TC-016045.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-016046 |  | PASS | step 1: test_data/TD-TC-016046.step1.auth-only.json; step 2: test_data/TD-TC-016046.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-016047 |  | PASS | step 1: test_data/TD-TC-016047.step1.auth-only.json; step 2: test_data/TD-TC-016047.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-016048 |  | PASS | test_data/TD-TC-016048.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015992 |  | PASS | test_data/TD-TC-015992.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015993 |  | PASS | test_data/TD-TC-015993.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015994 |  | PASS | test_data/TD-TC-015994.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015995 |  | PASS | test_data/TD-TC-015995.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015996 |  | PASS | test_data/TD-TC-015996.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015997 |  | PASS | step 1: test_data/TD-TC-015997.step1.auth-only.json; step 2: test_data/TD-TC-015997.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015998 |  | PASS | step 1: test_data/TD-TC-015998.step1.auth-only.json; step 2: test_data/TD-TC-015998.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-015999 |  | PASS | step 1: test_data/TD-TC-015999.step1.auth-only.json; step 2: test_data/TD-TC-015999.step2.completion.json; step 3: test_data/TD-TC-015999.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016000 |  | PASS | step 1: test_data/TD-TC-016000.step1.auth-only.json; step 2: test_data/TD-TC-016000.step2.completion.json; step 3: test_data/TD-TC-016000.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016001 |  | PASS | step 1: test_data/TD-TC-016001.step1.auth-only.json; step 2: test_data/TD-TC-016001.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016002 |  | PASS | step 1: test_data/TD-TC-016002.step1.auth-only.json; step 2: test_data/TD-TC-016002.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016003 |  | PASS | step 1: test_data/TD-TC-016003.step1.auth-only.json; step 2: test_data/TD-TC-016003.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016004 |  | PASS | step 1: test_data/TD-TC-016004.step1.auth-only.json; step 2: test_data/TD-TC-016004.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016005 |  | PASS | step 1: test_data/TD-TC-016005.step1.auth-only.json; step 2: test_data/TD-TC-016005.step2.cancellation.json; step 3: test_data/TD-TC-016005.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016006 |  | PASS | step 1: test_data/TD-TC-016006.step1.auth-only.json; step 2: test_data/TD-TC-016006.step2.cancellation.json; step 3: test_data/TD-TC-016006.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016007 |  | PASS | step 1: test_data/TD-TC-016007.step1.auth-only.json; step 2: test_data/TD-TC-016007.step2.completion.json; step 3: test_data/TD-TC-016007.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016008 |  | PASS | step 1: test_data/TD-TC-016008.step1.auth-only.json; step 2: test_data/TD-TC-016008.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-016009 |  | PASS | step 1: test_data/TD-TC-016009.step1.auth-only.json; step 2: test_data/TD-TC-016009.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016129 |  | PASS | test_data/TD-TC-016129.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016130 |  | PASS | test_data/TD-TC-016130.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016131 |  | PASS | test_data/TD-TC-016131.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016132 |  | PASS | step 1: test_data/TD-TC-016132.step1.balance-inquiry.json; step 2: test_data/TD-TC-016132.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016133 |  | PASS | test_data/TD-TC-016133.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-016139 |  | PASS | test_data/TD-TC-016139.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-016140 |  | PASS | test_data/TD-TC-016140.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-016141 |  | PASS | test_data/TD-TC-016141.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-016142 |  | PASS | step 1: test_data/TD-TC-016142.step1.balance-inquiry.json; step 2: test_data/TD-TC-016142.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-016143 |  | PASS | test_data/TD-TC-016143.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-016112 |  | PASS | test_data/TD-TC-016112.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-016113 |  | PASS | test_data/TD-TC-016113.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-016114 |  | PASS | test_data/TD-TC-016114.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-016115 |  | PASS | step 1: test_data/TD-TC-016115.step1.balance-inquiry.json; step 2: test_data/TD-TC-016115.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-016116 |  | PASS | test_data/TD-TC-016116.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-016147 |  | PASS | test_data/TD-TC-016147.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-016150 |  | PASS | test_data/TD-TC-016150.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-016118 |  | PASS | test_data/TD-TC-016118.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-016119 |  | PASS | test_data/TD-TC-016119.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-016120 |  | PASS | test_data/TD-TC-016120.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-016121 |  | PASS | step 1: test_data/TD-TC-016121.step1.balance-inquiry.json; step 2: test_data/TD-TC-016121.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-016122 |  | PASS | test_data/TD-TC-016122.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-016153 |  | PASS | test_data/TD-TC-016153.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-016134 |  | PASS | test_data/TD-TC-016134.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-016135 |  | PASS | test_data/TD-TC-016135.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-016136 |  | PASS | test_data/TD-TC-016136.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-016137 |  | PASS | step 1: test_data/TD-TC-016137.step1.balance-inquiry.json; step 2: test_data/TD-TC-016137.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-016138 |  | PASS | test_data/TD-TC-016138.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-016124 |  | PASS | test_data/TD-TC-016124.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-016125 |  | PASS | test_data/TD-TC-016125.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-016126 |  | PASS | test_data/TD-TC-016126.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-016127 |  | PASS | step 1: test_data/TD-TC-016127.step1.balance-inquiry.json; step 2: test_data/TD-TC-016127.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015830 |  | PASS | test_data/TD-TC-015830.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015831 |  | PASS | test_data/TD-TC-015831.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015832 |  | PASS | test_data/TD-TC-015832.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015834 |  | PASS | test_data/TD-TC-015834.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015835 |  | PASS | test_data/TD-TC-015835.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015836 |  | PASS | test_data/TD-TC-015836.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015837 |  | PASS | test_data/TD-TC-015837.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015838 |  | PASS | test_data/TD-TC-015838.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015840 |  | PASS | test_data/TD-TC-015840.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015841 |  | PASS | test_data/TD-TC-015841.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015848 |  | PASS | test_data/TD-TC-015848.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015849 |  | PASS | test_data/TD-TC-015849.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015850 |  | PASS | test_data/TD-TC-015850.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015851 |  | PASS | test_data/TD-TC-015851.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015852 |  | PASS | step 1: test_data/TD-TC-015852.step1.purchase.json; step 2: test_data/TD-TC-015852.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015853 |  | PASS | step 1: test_data/TD-TC-015853.step1.purchase.json; step 2: test_data/TD-TC-015853.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015854 |  | PASS | step 1: test_data/TD-TC-015854.step1.purchase.json; step 2: test_data/TD-TC-015854.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015855 |  | PASS | step 1: test_data/TD-TC-015855.step1.purchase.json; step 2: test_data/TD-TC-015855.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015856 |  | PASS | step 1: test_data/TD-TC-015856.step1.purchase.json; step 2: test_data/TD-TC-015856.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015857 |  | PASS | step 1: test_data/TD-TC-015857.step1.purchase.json; step 2: test_data/TD-TC-015857.step2.timeout-reversal.json; step 3: test_data/TD-TC-015857.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015858 |  | PASS | step 1: test_data/TD-TC-015858.step1.purchase.json; step 2: test_data/TD-TC-015858.step2.timeout-reversal.json; step 3: test_data/TD-TC-015858.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015859 |  | PASS | step 1: test_data/TD-TC-015859.step1.purchase.json; step 2: test_data/TD-TC-015859.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015860 |  | PASS | step 1: test_data/TD-TC-015860.step1.purchase.json; step 2: test_data/TD-TC-015860.step2.timeout-reversal.json; step 3: test_data/TD-TC-015860.step3.timeout-reversal.json; step 4: test_data/TD-TC-015860.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015861 |  | PASS | step 1: test_data/TD-TC-015861.step1.purchase.json; step 2: test_data/TD-TC-015861.step2.reversal.json; step 3: test_data/TD-TC-015861.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015862 |  | PASS | step 1: test_data/TD-TC-015862.step1.purchase.json; step 2: test_data/TD-TC-015862.step2.timeout-reversal.json; step 3: test_data/TD-TC-015862.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015863 |  | PASS | step 1: test_data/TD-TC-015863.step1.purchase.json; step 2: test_data/TD-TC-015863.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015865 |  | PASS | test_data/TD-TC-015865.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015866 |  | PASS | test_data/TD-TC-015866.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-015868 |  | PASS | test_data/TD-TC-015868.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015908 |  | PASS | test_data/TD-TC-015908.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015909 |  | PASS | test_data/TD-TC-015909.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015910 |  | PASS | test_data/TD-TC-015910.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015912 |  | PASS | test_data/TD-TC-015912.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015913 |  | PASS | test_data/TD-TC-015913.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015914 |  | PASS | test_data/TD-TC-015914.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015915 |  | PASS | test_data/TD-TC-015915.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015916 |  | PASS | test_data/TD-TC-015916.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015918 |  | PASS | test_data/TD-TC-015918.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015919 |  | PASS | test_data/TD-TC-015919.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015926 |  | PASS | test_data/TD-TC-015926.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015927 |  | PASS | test_data/TD-TC-015927.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015928 |  | PASS | test_data/TD-TC-015928.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015929 |  | PASS | test_data/TD-TC-015929.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015930 |  | PASS | test_data/TD-TC-015930.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015931 |  | PASS | step 1: test_data/TD-TC-015931.step1.purchase.json; step 2: test_data/TD-TC-015931.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015932 |  | PASS | step 1: test_data/TD-TC-015932.step1.purchase.json; step 2: test_data/TD-TC-015932.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015933 |  | PASS | step 1: test_data/TD-TC-015933.step1.purchase.json; step 2: test_data/TD-TC-015933.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015934 |  | PASS | step 1: test_data/TD-TC-015934.step1.purchase.json; step 2: test_data/TD-TC-015934.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015935 |  | PASS | step 1: test_data/TD-TC-015935.step1.purchase.json; step 2: test_data/TD-TC-015935.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015936 |  | PASS | step 1: test_data/TD-TC-015936.step1.purchase.json; step 2: test_data/TD-TC-015936.step2.timeout-reversal.json; step 3: test_data/TD-TC-015936.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015937 |  | PASS | step 1: test_data/TD-TC-015937.step1.purchase.json; step 2: test_data/TD-TC-015937.step2.timeout-reversal.json; step 3: test_data/TD-TC-015937.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015938 |  | PASS | step 1: test_data/TD-TC-015938.step1.purchase.json; step 2: test_data/TD-TC-015938.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015939 |  | PASS | step 1: test_data/TD-TC-015939.step1.purchase.json; step 2: test_data/TD-TC-015939.step2.timeout-reversal.json; step 3: test_data/TD-TC-015939.step3.timeout-reversal.json; step 4: test_data/TD-TC-015939.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015940 |  | PASS | step 1: test_data/TD-TC-015940.step1.purchase.json; step 2: test_data/TD-TC-015940.step2.reversal.json; step 3: test_data/TD-TC-015940.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015941 |  | PASS | step 1: test_data/TD-TC-015941.step1.purchase.json; step 2: test_data/TD-TC-015941.step2.timeout-reversal.json; step 3: test_data/TD-TC-015941.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015942 |  | PASS | step 1: test_data/TD-TC-015942.step1.purchase.json; step 2: test_data/TD-TC-015942.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015944 |  | PASS | test_data/TD-TC-015944.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015945 |  | PASS | test_data/TD-TC-015945.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-015947 |  | PASS | test_data/TD-TC-015947.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015704 |  | PASS | test_data/TD-TC-015704.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015705 |  | PASS | test_data/TD-TC-015705.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015706 |  | PASS | test_data/TD-TC-015706.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015707 |  | PASS | test_data/TD-TC-015707.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015708 |  | PASS | test_data/TD-TC-015708.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015709 |  | PASS | test_data/TD-TC-015709.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015710 |  | PASS | test_data/TD-TC-015710.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015711 |  | PASS | test_data/TD-TC-015711.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015712 |  | PASS | test_data/TD-TC-015712.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015713 |  | PASS | test_data/TD-TC-015713.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015714 |  | PASS | test_data/TD-TC-015714.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015715 |  | PASS | test_data/TD-TC-015715.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015716 |  | PASS | test_data/TD-TC-015716.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015717 |  | PASS | test_data/TD-TC-015717.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015718 |  | PASS | test_data/TD-TC-015718.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015719 |  | PASS | test_data/TD-TC-015719.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015720 |  | PASS | test_data/TD-TC-015720.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015721 |  | PASS | test_data/TD-TC-015721.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015722 |  | PASS | test_data/TD-TC-015722.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015723 |  | PASS | test_data/TD-TC-015723.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015724 |  | PASS | test_data/TD-TC-015724.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015725 |  | PASS | test_data/TD-TC-015725.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015726 |  | PASS | test_data/TD-TC-015726.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015727 |  | PASS | test_data/TD-TC-015727.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015728 |  | PASS | test_data/TD-TC-015728.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015729 |  | PASS | test_data/TD-TC-015729.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015730 |  | PASS | test_data/TD-TC-015730.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015731 |  | PASS | step 1: test_data/TD-TC-015731.step1.purchase.json; step 2: test_data/TD-TC-015731.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015732 |  | PASS | step 1: test_data/TD-TC-015732.step1.purchase.json; step 2: test_data/TD-TC-015732.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015733 |  | PASS | step 1: test_data/TD-TC-015733.step1.purchase.json; step 2: test_data/TD-TC-015733.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015734 |  | PASS | step 1: test_data/TD-TC-015734.step1.purchase.json; step 2: test_data/TD-TC-015734.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015735 |  | PASS | step 1: test_data/TD-TC-015735.step1.purchase.json; step 2: test_data/TD-TC-015735.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015736 |  | PASS | step 1: test_data/TD-TC-015736.step1.purchase.json; step 2: test_data/TD-TC-015736.step2.timeout-reversal.json; step 3: test_data/TD-TC-015736.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015737 |  | PASS | step 1: test_data/TD-TC-015737.step1.purchase.json; step 2: test_data/TD-TC-015737.step2.timeout-reversal.json; step 3: test_data/TD-TC-015737.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015738 |  | PASS | step 1: test_data/TD-TC-015738.step1.purchase.json; step 2: test_data/TD-TC-015738.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015739 |  | PASS | step 1: test_data/TD-TC-015739.step1.purchase.json; step 2: test_data/TD-TC-015739.step2.timeout-reversal.json; step 3: test_data/TD-TC-015739.step3.timeout-reversal.json; step 4: test_data/TD-TC-015739.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015740 |  | PASS | step 1: test_data/TD-TC-015740.step1.purchase.json; step 2: test_data/TD-TC-015740.step2.reversal.json; step 3: test_data/TD-TC-015740.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015741 |  | PASS | step 1: test_data/TD-TC-015741.step1.purchase.json; step 2: test_data/TD-TC-015741.step2.timeout-reversal.json; step 3: test_data/TD-TC-015741.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015742 |  | PASS | step 1: test_data/TD-TC-015742.step1.purchase.json; step 2: test_data/TD-TC-015742.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015743 |  | PASS | test_data/TD-TC-015743.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015745 |  | PASS | test_data/TD-TC-015745.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015746 |  | PASS | test_data/TD-TC-015746.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015747 |  | PASS | test_data/TD-TC-015747.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015748 |  | PASS | test_data/TD-TC-015748.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015749 |  | PASS | test_data/TD-TC-015749.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-015750 |  | PASS | test_data/TD-TC-015750.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-016151 |  | PASS | test_data/TD-TC-016151.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015751 |  | PASS | test_data/TD-TC-015751.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015752 |  | PASS | test_data/TD-TC-015752.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015753 |  | PASS | test_data/TD-TC-015753.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015754 |  | PASS | test_data/TD-TC-015754.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015755 |  | PASS | test_data/TD-TC-015755.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015756 |  | PASS | test_data/TD-TC-015756.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015757 |  | PASS | test_data/TD-TC-015757.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015758 |  | PASS | test_data/TD-TC-015758.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015759 |  | PASS | test_data/TD-TC-015759.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015760 |  | PASS | test_data/TD-TC-015760.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015761 |  | PASS | test_data/TD-TC-015761.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015762 |  | PASS | test_data/TD-TC-015762.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015763 |  | PASS | test_data/TD-TC-015763.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015764 |  | PASS | test_data/TD-TC-015764.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015765 |  | PASS | test_data/TD-TC-015765.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015766 |  | PASS | test_data/TD-TC-015766.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015767 |  | PASS | test_data/TD-TC-015767.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015768 |  | PASS | test_data/TD-TC-015768.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015769 |  | PASS | test_data/TD-TC-015769.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015770 |  | PASS | test_data/TD-TC-015770.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015771 |  | PASS | test_data/TD-TC-015771.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015772 |  | PASS | test_data/TD-TC-015772.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015773 |  | PASS | test_data/TD-TC-015773.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015774 |  | PASS | step 1: test_data/TD-TC-015774.step1.purchase.json; step 2: test_data/TD-TC-015774.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015775 |  | PASS | step 1: test_data/TD-TC-015775.step1.purchase.json; step 2: test_data/TD-TC-015775.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015776 |  | PASS | step 1: test_data/TD-TC-015776.step1.purchase.json; step 2: test_data/TD-TC-015776.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015777 |  | PASS | step 1: test_data/TD-TC-015777.step1.purchase.json; step 2: test_data/TD-TC-015777.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015778 |  | PASS | step 1: test_data/TD-TC-015778.step1.purchase.json; step 2: test_data/TD-TC-015778.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015779 |  | PASS | step 1: test_data/TD-TC-015779.step1.purchase.json; step 2: test_data/TD-TC-015779.step2.timeout-reversal.json; step 3: test_data/TD-TC-015779.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015780 |  | PASS | step 1: test_data/TD-TC-015780.step1.purchase.json; step 2: test_data/TD-TC-015780.step2.timeout-reversal.json; step 3: test_data/TD-TC-015780.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015781 |  | PASS | step 1: test_data/TD-TC-015781.step1.purchase.json; step 2: test_data/TD-TC-015781.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015782 |  | PASS | step 1: test_data/TD-TC-015782.step1.purchase.json; step 2: test_data/TD-TC-015782.step2.timeout-reversal.json; step 3: test_data/TD-TC-015782.step3.timeout-reversal.json; step 4: test_data/TD-TC-015782.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015783 |  | PASS | step 1: test_data/TD-TC-015783.step1.purchase.json; step 2: test_data/TD-TC-015783.step2.reversal.json; step 3: test_data/TD-TC-015783.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015784 |  | PASS | step 1: test_data/TD-TC-015784.step1.purchase.json; step 2: test_data/TD-TC-015784.step2.timeout-reversal.json; step 3: test_data/TD-TC-015784.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015785 |  | PASS | step 1: test_data/TD-TC-015785.step1.purchase.json; step 2: test_data/TD-TC-015785.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015786 |  | PASS | test_data/TD-TC-015786.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015788 |  | PASS | test_data/TD-TC-015788.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015789 |  | PASS | test_data/TD-TC-015789.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-015790 |  | PASS | test_data/TD-TC-015790.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015869 |  | PASS | test_data/TD-TC-015869.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015870 |  | PASS | test_data/TD-TC-015870.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015871 |  | PASS | test_data/TD-TC-015871.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015873 |  | PASS | test_data/TD-TC-015873.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015874 |  | PASS | test_data/TD-TC-015874.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015875 |  | PASS | test_data/TD-TC-015875.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015876 |  | PASS | test_data/TD-TC-015876.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015877 |  | PASS | test_data/TD-TC-015877.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015879 |  | PASS | test_data/TD-TC-015879.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015880 |  | PASS | test_data/TD-TC-015880.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015887 |  | PASS | test_data/TD-TC-015887.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015888 |  | PASS | test_data/TD-TC-015888.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015889 |  | PASS | test_data/TD-TC-015889.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015890 |  | PASS | test_data/TD-TC-015890.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015891 |  | PASS | step 1: test_data/TD-TC-015891.step1.purchase.json; step 2: test_data/TD-TC-015891.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015892 |  | PASS | step 1: test_data/TD-TC-015892.step1.purchase.json; step 2: test_data/TD-TC-015892.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015893 |  | PASS | step 1: test_data/TD-TC-015893.step1.purchase.json; step 2: test_data/TD-TC-015893.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015894 |  | PASS | step 1: test_data/TD-TC-015894.step1.purchase.json; step 2: test_data/TD-TC-015894.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015895 |  | PASS | step 1: test_data/TD-TC-015895.step1.purchase.json; step 2: test_data/TD-TC-015895.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015896 |  | PASS | step 1: test_data/TD-TC-015896.step1.purchase.json; step 2: test_data/TD-TC-015896.step2.timeout-reversal.json; step 3: test_data/TD-TC-015896.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015897 |  | PASS | step 1: test_data/TD-TC-015897.step1.purchase.json; step 2: test_data/TD-TC-015897.step2.timeout-reversal.json; step 3: test_data/TD-TC-015897.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015898 |  | PASS | step 1: test_data/TD-TC-015898.step1.purchase.json; step 2: test_data/TD-TC-015898.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015899 |  | PASS | step 1: test_data/TD-TC-015899.step1.purchase.json; step 2: test_data/TD-TC-015899.step2.timeout-reversal.json; step 3: test_data/TD-TC-015899.step3.timeout-reversal.json; step 4: test_data/TD-TC-015899.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015900 |  | PASS | step 1: test_data/TD-TC-015900.step1.purchase.json; step 2: test_data/TD-TC-015900.step2.reversal.json; step 3: test_data/TD-TC-015900.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015901 |  | PASS | step 1: test_data/TD-TC-015901.step1.purchase.json; step 2: test_data/TD-TC-015901.step2.timeout-reversal.json; step 3: test_data/TD-TC-015901.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015902 |  | PASS | step 1: test_data/TD-TC-015902.step1.purchase.json; step 2: test_data/TD-TC-015902.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015904 |  | PASS | test_data/TD-TC-015904.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015905 |  | PASS | test_data/TD-TC-015905.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-015907 |  | PASS | test_data/TD-TC-015907.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015791 |  | PASS | test_data/TD-TC-015791.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015792 |  | PASS | test_data/TD-TC-015792.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015793 |  | PASS | test_data/TD-TC-015793.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015795 |  | PASS | test_data/TD-TC-015795.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015796 |  | PASS | test_data/TD-TC-015796.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015797 |  | PASS | test_data/TD-TC-015797.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015798 |  | PASS | test_data/TD-TC-015798.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015799 |  | PASS | test_data/TD-TC-015799.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015801 |  | PASS | test_data/TD-TC-015801.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015802 |  | PASS | test_data/TD-TC-015802.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015809 |  | PASS | test_data/TD-TC-015809.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015810 |  | PASS | test_data/TD-TC-015810.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015811 |  | PASS | test_data/TD-TC-015811.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015812 |  | PASS | test_data/TD-TC-015812.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015813 |  | PASS | step 1: test_data/TD-TC-015813.step1.purchase.json; step 2: test_data/TD-TC-015813.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015814 |  | PASS | step 1: test_data/TD-TC-015814.step1.purchase.json; step 2: test_data/TD-TC-015814.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015815 |  | PASS | step 1: test_data/TD-TC-015815.step1.purchase.json; step 2: test_data/TD-TC-015815.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015816 |  | PASS | step 1: test_data/TD-TC-015816.step1.purchase.json; step 2: test_data/TD-TC-015816.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015817 |  | PASS | step 1: test_data/TD-TC-015817.step1.purchase.json; step 2: test_data/TD-TC-015817.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015818 |  | PASS | step 1: test_data/TD-TC-015818.step1.purchase.json; step 2: test_data/TD-TC-015818.step2.timeout-reversal.json; step 3: test_data/TD-TC-015818.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015819 |  | PASS | step 1: test_data/TD-TC-015819.step1.purchase.json; step 2: test_data/TD-TC-015819.step2.timeout-reversal.json; step 3: test_data/TD-TC-015819.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015820 |  | PASS | step 1: test_data/TD-TC-015820.step1.purchase.json; step 2: test_data/TD-TC-015820.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015821 |  | PASS | step 1: test_data/TD-TC-015821.step1.purchase.json; step 2: test_data/TD-TC-015821.step2.timeout-reversal.json; step 3: test_data/TD-TC-015821.step3.timeout-reversal.json; step 4: test_data/TD-TC-015821.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015822 |  | PASS | step 1: test_data/TD-TC-015822.step1.purchase.json; step 2: test_data/TD-TC-015822.step2.reversal.json; step 3: test_data/TD-TC-015822.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015823 |  | PASS | step 1: test_data/TD-TC-015823.step1.purchase.json; step 2: test_data/TD-TC-015823.step2.timeout-reversal.json; step 3: test_data/TD-TC-015823.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015824 |  | PASS | step 1: test_data/TD-TC-015824.step1.purchase.json; step 2: test_data/TD-TC-015824.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015827 |  | PASS | test_data/TD-TC-015827.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-015829 |  | PASS | test_data/TD-TC-015829.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016145 |  | PASS | test_data/TD-TC-016145.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016091 |  | PASS | test_data/TD-TC-016091.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016092 |  | PASS | test_data/TD-TC-016092.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016093 |  | PASS | test_data/TD-TC-016093.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016094 |  | PASS | step 1: test_data/TD-TC-016094.step1.return.json; step 2: test_data/TD-TC-016094.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016095 |  | PASS | step 1: test_data/TD-TC-016095.step1.return.json; step 2: test_data/TD-TC-016095.step2.void-return.json; step 3: test_data/TD-TC-016095.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016096 |  | PASS | step 1: test_data/TD-TC-016096.step1.return.json; step 2: test_data/TD-TC-016096.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-016097 |  | PASS | test_data/TD-TC-016097.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-016105 |  | PASS | test_data/TD-TC-016105.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-016106 |  | PASS | test_data/TD-TC-016106.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-016107 |  | PASS | test_data/TD-TC-016107.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-016108 |  | PASS | step 1: test_data/TD-TC-016108.step1.return.json; step 2: test_data/TD-TC-016108.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-016109 |  | PASS | step 1: test_data/TD-TC-016109.step1.return.json; step 2: test_data/TD-TC-016109.step2.void-return.json; step 3: test_data/TD-TC-016109.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-016110 |  | PASS | step 1: test_data/TD-TC-016110.step1.return.json; step 2: test_data/TD-TC-016110.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-016111 |  | PASS | test_data/TD-TC-016111.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACT | business_scenario | request | TC-016068 |  | PASS | test_data/TD-TC-016068.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACT | business_scenario | request | TC-016069 |  | PASS | test_data/TD-TC-016069.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACT | business_scenario | request | TC-016070 |  | PASS | test_data/TD-TC-016070.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACT | business_scenario | request | TC-016071 |  | PASS | step 1: test_data/TD-TC-016071.step1.return.json; step 2: test_data/TD-TC-016071.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACT | business_scenario | request | TC-016072 |  | PASS | step 1: test_data/TD-TC-016072.step1.return.json; step 2: test_data/TD-TC-016072.step2.void-return.json; step 3: test_data/TD-TC-016072.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACT | business_scenario | request | TC-016073 |  | PASS | step 1: test_data/TD-TC-016073.step1.return.json; step 2: test_data/TD-TC-016073.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACT | business_scenario | request | TC-016074 |  | PASS | test_data/TD-TC-016074.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACT | business_scenario | request | TC-016148 |  | PASS | test_data/TD-TC-016148.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-016076 |  | PASS | test_data/TD-TC-016076.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-016077 |  | PASS | test_data/TD-TC-016077.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-016078 |  | PASS | test_data/TD-TC-016078.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-016079 |  | PASS | step 1: test_data/TD-TC-016079.step1.return.json; step 2: test_data/TD-TC-016079.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-016080 |  | PASS | step 1: test_data/TD-TC-016080.step1.return.json; step 2: test_data/TD-TC-016080.step2.void-return.json; step 3: test_data/TD-TC-016080.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-016081 |  | PASS | step 1: test_data/TD-TC-016081.step1.return.json; step 2: test_data/TD-TC-016081.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-016082 |  | PASS | test_data/TD-TC-016082.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-016149 |  | PASS | test_data/TD-TC-016149.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_FALLBACK | business_scenario | request | TC-016098 |  | PASS | test_data/TD-TC-016098.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_FALLBACK | business_scenario | request | TC-016099 |  | PASS | test_data/TD-TC-016099.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_FALLBACK | business_scenario | request | TC-016100 |  | PASS | test_data/TD-TC-016100.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_FALLBACK | business_scenario | request | TC-016101 |  | PASS | step 1: test_data/TD-TC-016101.step1.return.json; step 2: test_data/TD-TC-016101.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_FALLBACK | business_scenario | request | TC-016102 |  | PASS | step 1: test_data/TD-TC-016102.step1.return.json; step 2: test_data/TD-TC-016102.step2.void-return.json; step 3: test_data/TD-TC-016102.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_FALLBACK | business_scenario | request | TC-016103 |  | PASS | step 1: test_data/TD-TC-016103.step1.return.json; step 2: test_data/TD-TC-016103.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_FALLBACK | business_scenario | request | TC-016104 |  | PASS | test_data/TD-TC-016104.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-MAGSTRIPE | business_scenario | request | TC-016084 |  | PASS | test_data/TD-TC-016084.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-MAGSTRIPE | business_scenario | request | TC-016085 |  | PASS | test_data/TD-TC-016085.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-MAGSTRIPE | business_scenario | request | TC-016086 |  | PASS | test_data/TD-TC-016086.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-MAGSTRIPE | business_scenario | request | TC-016087 |  | PASS | step 1: test_data/TD-TC-016087.step1.return.json; step 2: test_data/TD-TC-016087.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-MAGSTRIPE | business_scenario | request | TC-016088 |  | PASS | step 1: test_data/TD-TC-016088.step1.return.json; step 2: test_data/TD-TC-016088.step2.void-return.json; step 3: test_data/TD-TC-016088.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-MAGSTRIPE | business_scenario | request | TC-016089 |  | PASS | step 1: test_data/TD-TC-016089.step1.return.json; step 2: test_data/TD-TC-016089.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-EAD513C5 | BUYPASS ATL105 Interlink Debit | TS-ATL105-DEBIT-INTERLINK-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-EAD513C5 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Interlink Debit
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016011** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe — TC-016011 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016011.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016012** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe — TC-016012 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016012.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016013** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe — TC-016013 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016013.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016014** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe — TC-016014 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016014.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016015** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe — TC-016015 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016015.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016016** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe — TC-016016 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016016.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016016.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016016.step2.cancellation.json`
  - **TC-016017** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe — TC-016017 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016017.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016017.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016017.step2.completion.json`
  - **TC-016018** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe — TC-016018 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016018.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016018.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016018.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-016018.step3.reversal.json`
  - **TC-016019** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe — TC-016019 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016019.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016019.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016019.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016019.step3.timeout-reversal.json`
  - **TC-016020** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe — TC-016020 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016020.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016020.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016020.step2.completion.json`
  - **TC-016021** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe — TC-016021 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016021.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016021.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016021.step2.completion.json`
  - **TC-016022** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe — TC-016022 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016022.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016022.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016022.step2.cancellation.json`
  - **TC-016023** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe — TC-016023 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016023.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016023.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-016023.step2.split-tender.json`
  - **TC-016024** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe — TC-016024 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016024.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016024.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016024.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-016024.step3.cancellation.json`
  - **TC-016025** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe — TC-016025 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016025.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016025.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016025.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016025.step3.totals.json`
  - **TC-016026** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe — TC-016026 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016026.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016026.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016026.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016026.step3.totals.json`
  - **TC-016027** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe — TC-016027 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016027.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016027.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016027.step2.totals.json`
  - **TC-016028** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe — TC-016028 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016028.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016028.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016028.step2.completion.json`
  - **TC-016029** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe — TC-016029 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016029.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016049** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device — TC-016049 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016049.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016050** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device — TC-016050 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016050.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016051** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device — TC-016051 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016051.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016052** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device — TC-016052 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016052.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016053** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device — TC-016053 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016053.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016054** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device — TC-016054 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016054.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016054.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016054.step2.cancellation.json`
  - **TC-016055** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device — TC-016055 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016055.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016055.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016055.step2.completion.json`
  - **TC-016056** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device — TC-016056 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016056.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016056.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016056.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-016056.step3.reversal.json`
  - **TC-016057** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device — TC-016057 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016057.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016057.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016057.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016057.step3.timeout-reversal.json`
  - **TC-016058** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device — TC-016058 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016058.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016058.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016058.step2.completion.json`
  - **TC-016059** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device — TC-016059 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016059.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016059.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016059.step2.completion.json`
  - **TC-016060** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device — TC-016060 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016060.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016060.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016060.step2.cancellation.json`
  - **TC-016061** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device — TC-016061 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016061.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016061.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-016061.step2.split-tender.json`
  - **TC-016062** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device — TC-016062 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016062.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016062.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016062.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-016062.step3.cancellation.json`
  - **TC-016063** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device — TC-016063 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016063.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016063.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016063.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016063.step3.totals.json`
  - **TC-016064** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device — TC-016064 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016064.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016064.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016064.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016064.step3.totals.json`
  - **TC-016065** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device — TC-016065 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016065.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016065.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016065.step2.totals.json`
  - **TC-016066** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device — TC-016066 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016066.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016066.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016066.step2.completion.json`
  - **TC-016067** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device — TC-016067 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016067.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015948** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip — TC-015948 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015948.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015949** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip — TC-015949 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015949.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015950** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip — TC-015950 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015950.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015951** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip — TC-015951 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015951.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015952** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip — TC-015952 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015952.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015953** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip — TC-015953 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015953.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015953.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015953.step2.cancellation.json`
  - **TC-015954** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip — TC-015954 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015954.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015954.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015954.step2.completion.json`
  - **TC-015955** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip — TC-015955 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015955.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015955.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015955.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-015955.step3.reversal.json`
  - **TC-015956** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip — TC-015956 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015956.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015956.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015956.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015956.step3.timeout-reversal.json`
  - **TC-015957** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip — TC-015957 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015957.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015957.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015957.step2.completion.json`
  - **TC-015958** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip — TC-015958 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015958.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015958.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015958.step2.completion.json`
  - **TC-015959** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip — TC-015959 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015959.step1.auth-only.json` — 4 segments, 66 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015959.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015959.step2.cancellation.json`
  - **TC-015960** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip — TC-015960 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015960.step1.auth-only.json` — 4 segments, 77 elements (24 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015960.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-015960.step2.split-tender.json`
  - **TC-015961** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip — TC-015961 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015961.step1.auth-only.json` — 4 segments, 69 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015961.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015961.step2.completion.json`
  - **TC-015962** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip — TC-015962 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015962.step1.auth-only.json` — 4 segments, 69 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015962.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015962.step2.completion.json`
  - **TC-015963** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip — TC-015963 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015963.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015963.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015963.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-015963.step3.cancellation.json`
  - **TC-015964** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip — TC-015964 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015964.step1.auth-only.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015964.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015964.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015964.step3.totals.json`
  - **TC-015965** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip — TC-015965 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015965.step1.auth-only.json` — 5 segments, 83 elements (30 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015965.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015965.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015965.step3.totals.json`
  - **TC-015966** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip — TC-015966 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015966.step1.auth-only.json` — 5 segments, 56 elements (17 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015966.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015966.step2.totals.json`
  - **TC-015967** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip — TC-015967 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015967.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015968** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip — TC-015968 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015968.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015968.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015968.step2.completion.json`
  - **TC-016154** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip — TC-016154 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016154.json` — 4 segments, 33 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 145` (spec_derived, pNone)
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015970** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip — TC-015970 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015970.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015971** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip — TC-015971 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015971.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015972** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip — TC-015972 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015972.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015973** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip — TC-015973 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015973.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015974** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip — TC-015974 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015974.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015975** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip — TC-015975 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015975.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015975.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015975.step2.cancellation.json`
  - **TC-015976** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip — TC-015976 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015976.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015976.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015976.step2.completion.json`
  - **TC-015977** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip — TC-015977 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015977.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015977.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015977.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-015977.step3.reversal.json`
  - **TC-015978** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip — TC-015978 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015978.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015978.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015978.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015978.step3.timeout-reversal.json`
  - **TC-015979** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip — TC-015979 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015979.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015979.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015979.step2.completion.json`
  - **TC-015980** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip — TC-015980 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015980.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015980.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015980.step2.completion.json`
  - **TC-015981** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip — TC-015981 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015981.step1.auth-only.json` — 4 segments, 66 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015981.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015981.step2.cancellation.json`
  - **TC-015982** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip — TC-015982 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015982.step1.auth-only.json` — 4 segments, 77 elements (24 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015982.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-015982.step2.split-tender.json`
  - **TC-015983** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip — TC-015983 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015983.step1.auth-only.json` — 4 segments, 69 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015983.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015983.step2.completion.json`
  - **TC-015984** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip — TC-015984 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015984.step1.auth-only.json` — 4 segments, 69 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015984.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015984.step2.completion.json`
  - **TC-015985** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip — TC-015985 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015985.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015985.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015985.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-015985.step3.cancellation.json`
  - **TC-015986** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip — TC-015986 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015986.step1.auth-only.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015986.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015986.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015986.step3.totals.json`
  - **TC-015987** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip — TC-015987 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015987.step1.auth-only.json` — 5 segments, 83 elements (30 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015987.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015987.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015987.step3.totals.json`
  - **TC-015988** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip — TC-015988 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015988.step1.auth-only.json` — 5 segments, 56 elements (17 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015988.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015988.step2.totals.json`
  - **TC-015989** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip — TC-015989 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015989.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015990** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip — TC-015990 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015990.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015990.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015990.step2.completion.json`
  - **TC-016144** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip — TC-016144 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016144.json` — 4 segments, 33 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = ` (deliberate_violation, pNone); `100.SegmentLength = 141` (spec_derived, pNone)
  - **TC-016152** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip — TC-016152 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016152.json` — 4 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAAAA` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone)
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016030** — BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback — TC-016030 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016030.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016031** — BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback — TC-016031 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016031.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016032** — BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback — TC-016032 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016032.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016033** — BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback — TC-016033 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016033.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016034** — BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback — TC-016034 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016034.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016035** — BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback — TC-016035 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016035.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016035.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016035.step2.cancellation.json`
  - **TC-016036** — BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback — TC-016036 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016036.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016036.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016036.step2.completion.json`
  - **TC-016037** — BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback — TC-016037 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016037.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016037.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016037.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-016037.step3.reversal.json`
  - **TC-016038** — BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback — TC-016038 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016038.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016038.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016038.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016038.step3.timeout-reversal.json`
  - **TC-016039** — BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback — TC-016039 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016039.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016039.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016039.step2.completion.json`
  - **TC-016040** — BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback — TC-016040 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016040.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016040.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016040.step2.completion.json`
  - **TC-016041** — BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback — TC-016041 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016041.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016041.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016041.step2.cancellation.json`
  - **TC-016042** — BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback — TC-016042 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016042.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016042.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-016042.step2.split-tender.json`
  - **TC-016043** — BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback — TC-016043 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016043.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016043.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016043.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-016043.step3.cancellation.json`
  - **TC-016044** — BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback — TC-016044 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016044.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016044.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016044.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016044.step3.totals.json`
  - **TC-016045** — BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback — TC-016045 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016045.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016045.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016045.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016045.step3.totals.json`
  - **TC-016046** — BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback — TC-016046 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016046.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016046.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016046.step2.totals.json`
  - **TC-016047** — BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback — TC-016047 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016047.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016047.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016047.step2.completion.json`
  - **TC-016048** — BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback — TC-016048 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016048.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015992** — BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe — TC-015992 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015992.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015993** — BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe — TC-015993 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015993.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015994** — BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe — TC-015994 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015994.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015995** — BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe — TC-015995 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015995.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015996** — BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe — TC-015996 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015996.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015997** — BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe — TC-015997 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015997.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015997.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-015997.step2.cancellation.json`
  - **TC-015998** — BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe — TC-015998 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015998.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015998.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015998.step2.completion.json`
  - **TC-015999** — BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe — TC-015999 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015999.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-015999.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-015999.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-015999.step3.reversal.json`
  - **TC-016000** — BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe — TC-016000 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016000.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016000.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016000.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016000.step3.timeout-reversal.json`
  - **TC-016001** — BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe — TC-016001 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016001.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016001.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016001.step2.completion.json`
  - **TC-016002** — BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe — TC-016002 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016002.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016002.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016002.step2.completion.json`
  - **TC-016003** — BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe — TC-016003 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016003.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016003.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016003.step2.cancellation.json`
  - **TC-016004** — BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe — TC-016004 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016004.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016004.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-016004.step2.split-tender.json`
  - **TC-016005** — BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe — TC-016005 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016005.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016005.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016005.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-016005.step3.cancellation.json`
  - **TC-016006** — BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe — TC-016006 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016006.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016006.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-016006.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016006.step3.totals.json`
  - **TC-016007** — BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe — TC-016007 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016007.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016007.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016007.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016007.step3.totals.json`
  - **TC-016008** — BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe — TC-016008 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016008.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016008.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016008.step2.totals.json`
  - **TC-016009** — BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe — TC-016009 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016009.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-016009.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-016009.step2.completion.json`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016129** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Magnetic Stripe — TC-016129 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016129.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016130** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Magnetic Stripe — TC-016130 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016130.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016131** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Magnetic Stripe — TC-016131 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016131.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016132** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Magnetic Stripe — TC-016132 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016132.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-016132.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016132.step2.totals.json`
  - **TC-016133** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Magnetic Stripe — TC-016133 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016133.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016139** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-016139 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016139.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016140** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-016140 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016140.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016141** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-016141 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016141.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016142** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-016142 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016142.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-016142.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016142.step2.totals.json`
  - **TC-016143** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-016143 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016143.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACT** — BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016112** — BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contact Chip — TC-016112 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016112.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016113** — BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contact Chip — TC-016113 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016113.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016114** — BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contact Chip — TC-016114 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016114.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016115** — BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contact Chip — TC-016115 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016115.step1.balance-inquiry.json` — 5 segments, 56 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 042` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-016115.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016115.step2.totals.json`
  - **TC-016116** — BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contact Chip — TC-016116 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016116.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016147** — BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contact Chip — TC-016147 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016147.json` — 4 segments, 31 elements (11 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 117` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016150** — BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contact Chip — TC-016150 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016150.json` — 4 segments, 32 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 128` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACTLESS** — BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016118** — BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contactless Chip — TC-016118 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016118.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016119** — BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contactless Chip — TC-016119 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016119.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016120** — BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contactless Chip — TC-016120 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016120.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016121** — BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contactless Chip — TC-016121 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016121.step1.balance-inquiry.json` — 5 segments, 56 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 042` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-016121.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016121.step2.totals.json`
  - **TC-016122** — BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contactless Chip — TC-016122 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016122.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016153** — BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contactless Chip — TC-016153 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016153.json` — 4 segments, 33 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.LocalDateandLocalTime = 00000000000` (deliberate_violation, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 152` (spec_derived, pNone)
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_FALLBACK** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016134** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Chip Fallback — TC-016134 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016134.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016135** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Chip Fallback — TC-016135 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016135.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016136** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Chip Fallback — TC-016136 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016136.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016137** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Chip Fallback — TC-016137 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016137.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-016137.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016137.step2.totals.json`
  - **TC-016138** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Chip Fallback — TC-016138 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016138.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016124** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Magnetic Stripe — TC-016124 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016124.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016125** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Magnetic Stripe — TC-016125 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016125.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016126** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Magnetic Stripe — TC-016126 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016126.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-016127** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Magnetic Stripe — TC-016127 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016127.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-016127.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016127.step2.totals.json`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015830** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015830 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015830.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015831** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015831 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015831.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015832** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015832 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015832.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015834** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015834 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015834.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015835** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015835 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015835.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015836** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015836 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015836.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015837** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015837 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015837.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015838** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015838 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015838.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015840** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015840 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015840.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015841** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015841 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015841.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015848** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015848 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015848.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015849** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015849 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015849.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015850** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015850 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015850.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015851** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015851 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015851.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015852** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015852 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015852.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015852.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-015852.step2.reversal.json`
  - **TC-015853** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015853 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015853.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015853.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015853.step2.timeout-reversal.json`
  - **TC-015854** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015854 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015854.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015854.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-015854.step2.void.json`
  - **TC-015855** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015855 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015855.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015855.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015855.step2.timeout-reversal.json`
  - **TC-015856** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015856 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015856.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015856.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-015856.step2.split-tender.json`
  - **TC-015857** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015857 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015857.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015857.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015857.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015857.step3.timeout-reversal.json`
  - **TC-015858** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015858 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015858.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015858.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015858.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-015858.step3.purchase.json`
  - **TC-015859** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015859 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015859.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015859.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015859.step2.timeout-reversal.json`
  - **TC-015860** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015860 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015860.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015860.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015860.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015860.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015860.step4.timeout-reversal.json`
  - **TC-015861** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015861 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015861.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015861.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-015861.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015861.step3.totals.json`
  - **TC-015862** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015862 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015862.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015862.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015862.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015862.step3.totals.json`
  - **TC-015863** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015863 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015863.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015863.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015863.step2.totals.json`
  - **TC-015865** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015865 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015865.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015866** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015866 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015866.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015868** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe — TC-015868 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015868.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015908** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015908 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015908.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015909** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015909 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015909.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015910** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015910 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015910.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015912** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015912 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015912.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015913** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015913 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015913.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015914** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015914 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015914.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015915** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015915 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015915.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015916** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015916 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015916.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015918** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015918 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015918.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015919** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015919 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015919.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015926** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015926 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015926.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015927** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015927 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015927.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015928** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015928 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015928.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015929** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015929 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015929.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015930** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015930 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015930.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015931** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015931 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015931.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015931.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-015931.step2.reversal.json`
  - **TC-015932** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015932 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015932.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015932.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015932.step2.timeout-reversal.json`
  - **TC-015933** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015933 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015933.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015933.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-015933.step2.void.json`
  - **TC-015934** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015934 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015934.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015934.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015934.step2.timeout-reversal.json`
  - **TC-015935** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015935 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015935.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015935.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-015935.step2.split-tender.json`
  - **TC-015936** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015936 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015936.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015936.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015936.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015936.step3.timeout-reversal.json`
  - **TC-015937** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015937 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015937.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015937.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015937.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-015937.step3.purchase.json`
  - **TC-015938** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015938 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015938.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015938.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015938.step2.timeout-reversal.json`
  - **TC-015939** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015939 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015939.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015939.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015939.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015939.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015939.step4.timeout-reversal.json`
  - **TC-015940** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015940 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015940.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015940.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-015940.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015940.step3.totals.json`
  - **TC-015941** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015941 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015941.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015941.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015941.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015941.step3.totals.json`
  - **TC-015942** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015942 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015942.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015942.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015942.step2.totals.json`
  - **TC-015944** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015944 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015944.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015945** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015945 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015945.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015947** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-015947 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015947.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE@MCC_5542** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015704** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015704 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015704.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015705** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015705 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015705.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015706** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015706 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015706.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015707** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015707 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015707.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015708** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015708 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015708.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015709** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015709 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015709.json` — 4 segments, 42 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015710** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015710 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015710.json` — 4 segments, 42 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015711** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015711 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015711.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015712** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015712 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015712.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015713** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015713 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015713.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015714** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015714 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015714.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015715** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015715 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015715.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015716** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015716 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015716.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015717** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015717 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015717.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015718** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015718 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015718.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015719** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015719 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015719.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015720** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015720 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015720.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015721** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015721 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015721.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015722** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015722 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015722.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015723** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015723 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015723.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015724** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015724 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015724.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015725** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015725 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015725.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015726** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015726 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015726.json` — 4 segments, 42 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015727** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015727 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015727.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015728** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015728 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015728.json` — 4 segments, 42 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015729** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015729 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015729.json` — 4 segments, 39 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015730** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015730 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015730.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015731** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015731 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015731.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015731.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-015731.step2.reversal.json`
  - **TC-015732** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015732 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015732.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015732.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015732.step2.timeout-reversal.json`
  - **TC-015733** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015733 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015733.step1.purchase.json` — 4 segments, 66 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015733.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-015733.step2.void.json`
  - **TC-015734** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015734 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015734.step1.purchase.json` — 4 segments, 66 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015734.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015734.step2.timeout-reversal.json`
  - **TC-015735** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015735 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015735.step1.purchase.json` — 4 segments, 77 elements (24 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015735.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-015735.step2.split-tender.json`
  - **TC-015736** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015736 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015736.step1.purchase.json` — 4 segments, 93 elements (30 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015736.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015736.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015736.step3.timeout-reversal.json`
  - **TC-015737** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015737 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015737.step1.purchase.json` — 4 segments, 105 elements (33 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015737.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015737.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-015737.step3.purchase.json`
  - **TC-015738** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015738 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015738.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015738.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015738.step2.timeout-reversal.json`
  - **TC-015739** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015739 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015739.step1.purchase.json` — 4 segments, 120 elements (39 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015739.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015739.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015739.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015739.step4.timeout-reversal.json`
  - **TC-015740** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015740 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015740.step1.purchase.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015740.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-015740.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015740.step3.totals.json`
  - **TC-015741** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015741 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015741.step1.purchase.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015741.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015741.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015741.step3.totals.json`
  - **TC-015742** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015742 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015742.step1.purchase.json` — 5 segments, 56 elements (17 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015742.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015742.step2.totals.json`
  - **TC-015743** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015743 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015743.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015745** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015745 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015745.json` — 4 segments, 42 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015746** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015746 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015746.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015747** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015747 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015747.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015748** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015748 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015748.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015749** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015749 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015749.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015750** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-015750 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015750.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016151** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip — TC-016151 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016151.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@MCC_5542** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015751** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015751 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015751.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015752** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015752 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015752.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015753** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015753 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015753.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015754** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015754 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015754.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015755** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015755 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015755.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015756** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015756 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015756.json` — 4 segments, 42 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015757** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015757 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015757.json` — 4 segments, 42 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015758** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015758 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015758.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015759** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015759 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015759.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015760** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015760 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015760.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015761** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015761 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015761.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015762** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015762 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015762.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015763** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015763 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015763.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015764** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015764 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015764.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015765** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015765 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015765.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015766** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015766 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015766.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015767** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015767 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015767.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015768** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015768 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015768.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015769** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015769 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015769.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015770** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015770 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015770.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015771** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015771 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015771.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015772** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015772 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015772.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015773** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015773 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015773.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015774** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015774 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015774.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015774.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-015774.step2.reversal.json`
  - **TC-015775** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015775 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015775.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015775.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015775.step2.timeout-reversal.json`
  - **TC-015776** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015776 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015776.step1.purchase.json` — 4 segments, 66 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015776.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-015776.step2.void.json`
  - **TC-015777** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015777 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015777.step1.purchase.json` — 4 segments, 66 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015777.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015777.step2.timeout-reversal.json`
  - **TC-015778** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015778 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015778.step1.purchase.json` — 4 segments, 77 elements (24 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015778.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-015778.step2.split-tender.json`
  - **TC-015779** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015779 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015779.step1.purchase.json` — 4 segments, 93 elements (30 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015779.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015779.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015779.step3.timeout-reversal.json`
  - **TC-015780** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015780 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015780.step1.purchase.json` — 4 segments, 105 elements (33 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015780.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015780.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-015780.step3.purchase.json`
  - **TC-015781** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015781 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015781.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015781.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015781.step2.timeout-reversal.json`
  - **TC-015782** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015782 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015782.step1.purchase.json` — 4 segments, 120 elements (39 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015782.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015782.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015782.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015782.step4.timeout-reversal.json`
  - **TC-015783** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015783 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015783.step1.purchase.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015783.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-015783.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015783.step3.totals.json`
  - **TC-015784** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015784 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015784.step1.purchase.json` — 5 segments, 80 elements (26 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015784.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015784.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015784.step3.totals.json`
  - **TC-015785** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015785 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015785.step1.purchase.json` — 5 segments, 56 elements (17 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015785.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015785.step2.totals.json`
  - **TC-015786** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015786 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015786.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015788** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015788 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015788.json` — 4 segments, 42 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015789** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015789 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015789.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015790** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip — TC-015790 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015790.json` — 4 segments, 42 elements (16 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@MCC_5542** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015869** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015869 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015869.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015870** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015870 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015870.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015871** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015871 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015871.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015873** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015873 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015873.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015874** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015874 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015874.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015875** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015875 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015875.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015876** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015876 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015876.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015877** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015877 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015877.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015879** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015879 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015879.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015880** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015880 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015880.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015887** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015887 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015887.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015888** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015888 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015888.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015889** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015889 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015889.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015890** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015890 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015890.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015891** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015891 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015891.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015891.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-015891.step2.reversal.json`
  - **TC-015892** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015892 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015892.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015892.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015892.step2.timeout-reversal.json`
  - **TC-015893** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015893 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015893.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015893.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-015893.step2.void.json`
  - **TC-015894** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015894 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015894.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015894.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015894.step2.timeout-reversal.json`
  - **TC-015895** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015895 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015895.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015895.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-015895.step2.split-tender.json`
  - **TC-015896** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015896 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015896.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015896.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015896.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015896.step3.timeout-reversal.json`
  - **TC-015897** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015897 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015897.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015897.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015897.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-015897.step3.purchase.json`
  - **TC-015898** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015898 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015898.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015898.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015898.step2.timeout-reversal.json`
  - **TC-015899** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015899 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015899.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015899.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015899.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015899.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015899.step4.timeout-reversal.json`
  - **TC-015900** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015900 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015900.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015900.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-015900.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015900.step3.totals.json`
  - **TC-015901** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015901 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015901.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015901.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015901.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015901.step3.totals.json`
  - **TC-015902** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015902 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015902.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015902.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015902.step2.totals.json`
  - **TC-015904** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015904 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015904.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015905** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015905 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015905.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015907** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback — TC-015907 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015907.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@MCC_5542** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-015791** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015791 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015791.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015792** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015792 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015792.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015793** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015793 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015793.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015795** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015795 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015795.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015796** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015796 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015796.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015797** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015797 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015797.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015798** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015798 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015798.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015799** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015799 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015799.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015801** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015801 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015801.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015802** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015802 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015802.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015809** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015809 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015809.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015810** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015810 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015810.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015811** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015811 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015811.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015812** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015812 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015812.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015813** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015813 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015813.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015813.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-015813.step2.reversal.json`
  - **TC-015814** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015814 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015814.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015814.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015814.step2.timeout-reversal.json`
  - **TC-015815** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015815 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015815.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015815.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-015815.step2.void.json`
  - **TC-015816** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015816 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015816.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015816.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015816.step2.timeout-reversal.json`
  - **TC-015817** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015817 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015817.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015817.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-015817.step2.split-tender.json`
  - **TC-015818** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015818 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015818.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015818.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015818.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015818.step3.timeout-reversal.json`
  - **TC-015819** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015819 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015819.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015819.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015819.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-015819.step3.purchase.json`
  - **TC-015820** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015820 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015820.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015820.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015820.step2.timeout-reversal.json`
  - **TC-015821** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015821 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015821.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015821.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015821.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015821.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015821.step4.timeout-reversal.json`
  - **TC-015822** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015822 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015822.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015822.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-015822.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015822.step3.totals.json`
  - **TC-015823** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015823 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015823.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015823.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-015823.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-015823.step3.totals.json`
  - **TC-015824** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015824 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015824.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-015824.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-015824.step2.totals.json`
  - **TC-015827** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015827 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015827.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-015829** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-015829 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-015829.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016145** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe — TC-016145 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016145.json` — 3 segments, 20 elements (8 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 141` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016091** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Magnetic Stripe — TC-016091 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016091.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016092** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Magnetic Stripe — TC-016092 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016092.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016093** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Magnetic Stripe — TC-016093 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016093.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016094** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Magnetic Stripe — TC-016094 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016094.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016094.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016094.step2.void-return.json`
  - **TC-016095** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Magnetic Stripe — TC-016095 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016095.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016095.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016095.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016095.step3.totals.json`
  - **TC-016096** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Magnetic Stripe — TC-016096 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016096.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016096.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016096.step2.totals.json`
  - **TC-016097** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Magnetic Stripe — TC-016097 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016097.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016105** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Mobile Commerce Device — TC-016105 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016105.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016106** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Mobile Commerce Device — TC-016106 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016106.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016107** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Mobile Commerce Device — TC-016107 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016107.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016108** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Mobile Commerce Device — TC-016108 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016108.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016108.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016108.step2.void-return.json`
  - **TC-016109** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Mobile Commerce Device — TC-016109 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016109.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016109.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016109.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016109.step3.totals.json`
  - **TC-016110** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Mobile Commerce Device — TC-016110 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016110.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016110.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016110.step2.totals.json`
  - **TC-016111** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Mobile Commerce Device — TC-016111 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016111.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACT** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016068** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contact Chip — TC-016068 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016068.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016069** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contact Chip — TC-016069 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016069.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016070** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contact Chip — TC-016070 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016070.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016071** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contact Chip — TC-016071 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016071.step1.return.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016071.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016071.step2.void-return.json`
  - **TC-016072** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contact Chip — TC-016072 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016072.step1.return.json` — 5 segments, 83 elements (30 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016072.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016072.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016072.step3.totals.json`
  - **TC-016073** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contact Chip — TC-016073 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016073.step1.return.json` — 5 segments, 56 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016073.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016073.step2.totals.json`
  - **TC-016074** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contact Chip — TC-016074 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016074.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016148** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contact Chip — TC-016148 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016148.json` — 4 segments, 33 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 145` (spec_derived, pNone)
- **TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016076** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contactless Chip — TC-016076 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016076.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016077** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contactless Chip — TC-016077 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016077.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016078** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contactless Chip — TC-016078 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016078.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016079** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contactless Chip — TC-016079 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016079.step1.return.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016079.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016079.step2.void-return.json`
  - **TC-016080** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contactless Chip — TC-016080 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016080.step1.return.json` — 5 segments, 83 elements (30 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016080.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016080.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016080.step3.totals.json`
  - **TC-016081** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contactless Chip — TC-016081 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016081.step1.return.json` — 5 segments, 56 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016081.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016081.step2.totals.json`
  - **TC-016082** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contactless Chip — TC-016082 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016082.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016149** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contactless Chip — TC-016149 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016149.json` — 4 segments, 33 elements (11 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 145` (spec_derived, pNone)
- **TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_FALLBACK** — BUYPASS ATL105 Interlink Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016098** — BUYPASS ATL105 Interlink Debit Merchandise Return – Chip Fallback — TC-016098 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016098.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016099** — BUYPASS ATL105 Interlink Debit Merchandise Return – Chip Fallback — TC-016099 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016099.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016100** — BUYPASS ATL105 Interlink Debit Merchandise Return – Chip Fallback — TC-016100 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016100.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016101** — BUYPASS ATL105 Interlink Debit Merchandise Return – Chip Fallback — TC-016101 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016101.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016101.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016101.step2.void-return.json`
  - **TC-016102** — BUYPASS ATL105 Interlink Debit Merchandise Return – Chip Fallback — TC-016102 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016102.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016102.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016102.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016102.step3.totals.json`
  - **TC-016103** — BUYPASS ATL105 Interlink Debit Merchandise Return – Chip Fallback — TC-016103 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016103.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016103.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016103.step2.totals.json`
  - **TC-016104** — BUYPASS ATL105 Interlink Debit Merchandise Return – Chip Fallback — TC-016104 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016104.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Interlink Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Interlink Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink Debit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-MAGSTRIPE** — BUYPASS ATL105 Interlink Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016084** — BUYPASS ATL105 Interlink Debit Merchandise Return – Magnetic Stripe — TC-016084 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016084.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016085** — BUYPASS ATL105 Interlink Debit Merchandise Return – Magnetic Stripe — TC-016085 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016085.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016086** — BUYPASS ATL105 Interlink Debit Merchandise Return – Magnetic Stripe — TC-016086 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016086.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016087** — BUYPASS ATL105 Interlink Debit Merchandise Return – Magnetic Stripe — TC-016087 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016087.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016087.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016087.step2.void-return.json`
  - **TC-016088** — BUYPASS ATL105 Interlink Debit Merchandise Return – Magnetic Stripe — TC-016088 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016088.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016088.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-016088.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016088.step3.totals.json`
  - **TC-016089** — BUYPASS ATL105 Interlink Debit Merchandise Return – Magnetic Stripe — TC-016089 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016089.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-016089.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016089.step2.totals.json`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Interlink Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Interlink Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Interlink Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Interlink Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Interlink Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-INTERLINK-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Interlink Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
