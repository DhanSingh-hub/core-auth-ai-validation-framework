# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-1c53ac8c85` · Filter `full-atl105` · Selection `{"network": ["JEANIE_DIRECT"], "platform": ["BUYPASS"], "program": ["DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T15:44:26.904497+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T15:44:28.546303+00:00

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
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026169 |  | PASS | test_data/TD-TC-026169.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026170 |  | PASS | test_data/TD-TC-026170.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026171 |  | PASS | test_data/TD-TC-026171.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026172 |  | PASS | test_data/TD-TC-026172.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026173 |  | PASS | step 1: test_data/TD-TC-026173.step1.auth-only.json; step 2: test_data/TD-TC-026173.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026174 |  | PASS | step 1: test_data/TD-TC-026174.step1.auth-only.json; step 2: test_data/TD-TC-026174.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026175 |  | PASS | step 1: test_data/TD-TC-026175.step1.auth-only.json; step 2: test_data/TD-TC-026175.step2.completion.json; step 3: test_data/TD-TC-026175.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026176 |  | PASS | step 1: test_data/TD-TC-026176.step1.auth-only.json; step 2: test_data/TD-TC-026176.step2.completion.json; step 3: test_data/TD-TC-026176.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026177 |  | PASS | step 1: test_data/TD-TC-026177.step1.auth-only.json; step 2: test_data/TD-TC-026177.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026178 |  | PASS | step 1: test_data/TD-TC-026178.step1.auth-only.json; step 2: test_data/TD-TC-026178.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026179 |  | PASS | step 1: test_data/TD-TC-026179.step1.auth-only.json; step 2: test_data/TD-TC-026179.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026180 |  | PASS | step 1: test_data/TD-TC-026180.step1.auth-only.json; step 2: test_data/TD-TC-026180.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026181 |  | PASS | step 1: test_data/TD-TC-026181.step1.auth-only.json; step 2: test_data/TD-TC-026181.step2.cancellation.json; step 3: test_data/TD-TC-026181.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026182 |  | PASS | step 1: test_data/TD-TC-026182.step1.auth-only.json; step 2: test_data/TD-TC-026182.step2.cancellation.json; step 3: test_data/TD-TC-026182.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026183 |  | PASS | step 1: test_data/TD-TC-026183.step1.auth-only.json; step 2: test_data/TD-TC-026183.step2.completion.json; step 3: test_data/TD-TC-026183.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026184 |  | PASS | step 1: test_data/TD-TC-026184.step1.auth-only.json; step 2: test_data/TD-TC-026184.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026185 |  | PASS | step 1: test_data/TD-TC-026185.step1.auth-only.json; step 2: test_data/TD-TC-026185.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026186 |  | PASS | test_data/TD-TC-026186.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026187 |  | PASS | test_data/TD-TC-026187.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026188 |  | PASS | test_data/TD-TC-026188.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026189 |  | PASS | test_data/TD-TC-026189.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026190 |  | PASS | test_data/TD-TC-026190.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026191 |  | PASS | step 1: test_data/TD-TC-026191.step1.auth-only.json; step 2: test_data/TD-TC-026191.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026192 |  | PASS | step 1: test_data/TD-TC-026192.step1.auth-only.json; step 2: test_data/TD-TC-026192.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026193 |  | PASS | step 1: test_data/TD-TC-026193.step1.auth-only.json; step 2: test_data/TD-TC-026193.step2.completion.json; step 3: test_data/TD-TC-026193.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026194 |  | PASS | step 1: test_data/TD-TC-026194.step1.auth-only.json; step 2: test_data/TD-TC-026194.step2.completion.json; step 3: test_data/TD-TC-026194.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026195 |  | PASS | step 1: test_data/TD-TC-026195.step1.auth-only.json; step 2: test_data/TD-TC-026195.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026196 |  | PASS | step 1: test_data/TD-TC-026196.step1.auth-only.json; step 2: test_data/TD-TC-026196.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026197 |  | PASS | step 1: test_data/TD-TC-026197.step1.auth-only.json; step 2: test_data/TD-TC-026197.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026198 |  | PASS | step 1: test_data/TD-TC-026198.step1.auth-only.json; step 2: test_data/TD-TC-026198.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026199 |  | PASS | step 1: test_data/TD-TC-026199.step1.auth-only.json; step 2: test_data/TD-TC-026199.step2.cancellation.json; step 3: test_data/TD-TC-026199.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026200 |  | PASS | step 1: test_data/TD-TC-026200.step1.auth-only.json; step 2: test_data/TD-TC-026200.step2.cancellation.json; step 3: test_data/TD-TC-026200.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026201 |  | PASS | step 1: test_data/TD-TC-026201.step1.auth-only.json; step 2: test_data/TD-TC-026201.step2.completion.json; step 3: test_data/TD-TC-026201.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026202 |  | PASS | step 1: test_data/TD-TC-026202.step1.auth-only.json; step 2: test_data/TD-TC-026202.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026203 |  | PASS | step 1: test_data/TD-TC-026203.step1.auth-only.json; step 2: test_data/TD-TC-026203.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026204 |  | PASS | test_data/TD-TC-026204.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026241 |  | PASS | test_data/TD-TC-026241.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026151 |  | PASS | test_data/TD-TC-026151.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026152 |  | PASS | test_data/TD-TC-026152.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026153 |  | PASS | test_data/TD-TC-026153.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026154 |  | PASS | test_data/TD-TC-026154.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026155 |  | PASS | step 1: test_data/TD-TC-026155.step1.auth-only.json; step 2: test_data/TD-TC-026155.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026156 |  | PASS | step 1: test_data/TD-TC-026156.step1.auth-only.json; step 2: test_data/TD-TC-026156.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026157 |  | PASS | step 1: test_data/TD-TC-026157.step1.auth-only.json; step 2: test_data/TD-TC-026157.step2.completion.json; step 3: test_data/TD-TC-026157.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026158 |  | PASS | step 1: test_data/TD-TC-026158.step1.auth-only.json; step 2: test_data/TD-TC-026158.step2.completion.json; step 3: test_data/TD-TC-026158.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026159 |  | PASS | step 1: test_data/TD-TC-026159.step1.auth-only.json; step 2: test_data/TD-TC-026159.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026160 |  | PASS | step 1: test_data/TD-TC-026160.step1.auth-only.json; step 2: test_data/TD-TC-026160.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026161 |  | PASS | step 1: test_data/TD-TC-026161.step1.auth-only.json; step 2: test_data/TD-TC-026161.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026162 |  | PASS | step 1: test_data/TD-TC-026162.step1.auth-only.json; step 2: test_data/TD-TC-026162.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026163 |  | PASS | step 1: test_data/TD-TC-026163.step1.auth-only.json; step 2: test_data/TD-TC-026163.step2.cancellation.json; step 3: test_data/TD-TC-026163.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026164 |  | PASS | step 1: test_data/TD-TC-026164.step1.auth-only.json; step 2: test_data/TD-TC-026164.step2.cancellation.json; step 3: test_data/TD-TC-026164.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026165 |  | PASS | step 1: test_data/TD-TC-026165.step1.auth-only.json; step 2: test_data/TD-TC-026165.step2.completion.json; step 3: test_data/TD-TC-026165.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026166 |  | PASS | step 1: test_data/TD-TC-026166.step1.auth-only.json; step 2: test_data/TD-TC-026166.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026167 |  | PASS | step 1: test_data/TD-TC-026167.step1.auth-only.json; step 2: test_data/TD-TC-026167.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026243 |  | PASS | test_data/TD-TC-026243.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-026244 |  | PASS | test_data/TD-TC-026244.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026231 |  | PASS | test_data/TD-TC-026231.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026232 |  | PASS | test_data/TD-TC-026232.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026233 |  | PASS | test_data/TD-TC-026233.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026234 |  | PASS | step 1: test_data/TD-TC-026234.step1.balance-inquiry.json; step 2: test_data/TD-TC-026234.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026235 |  | PASS | test_data/TD-TC-026235.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-026236 |  | PASS | test_data/TD-TC-026236.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-026237 |  | PASS | test_data/TD-TC-026237.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-026238 |  | PASS | test_data/TD-TC-026238.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-026239 |  | PASS | step 1: test_data/TD-TC-026239.step1.balance-inquiry.json; step 2: test_data/TD-TC-026239.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-026240 |  | PASS | test_data/TD-TC-026240.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-026226 |  | PASS | test_data/TD-TC-026226.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-026227 |  | PASS | test_data/TD-TC-026227.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-026228 |  | PASS | test_data/TD-TC-026228.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-026229 |  | PASS | step 1: test_data/TD-TC-026229.step1.balance-inquiry.json; step 2: test_data/TD-TC-026229.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026072 |  | PASS | test_data/TD-TC-026072.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026073 |  | PASS | test_data/TD-TC-026073.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026074 |  | PASS | test_data/TD-TC-026074.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026076 |  | PASS | test_data/TD-TC-026076.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026077 |  | PASS | test_data/TD-TC-026077.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026078 |  | PASS | test_data/TD-TC-026078.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026079 |  | PASS | test_data/TD-TC-026079.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026080 |  | PASS | test_data/TD-TC-026080.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026082 |  | PASS | test_data/TD-TC-026082.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026083 |  | PASS | test_data/TD-TC-026083.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026090 |  | PASS | test_data/TD-TC-026090.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026091 |  | PASS | test_data/TD-TC-026091.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026092 |  | PASS | test_data/TD-TC-026092.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026093 |  | PASS | test_data/TD-TC-026093.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026094 |  | PASS | step 1: test_data/TD-TC-026094.step1.purchase.json; step 2: test_data/TD-TC-026094.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026095 |  | PASS | step 1: test_data/TD-TC-026095.step1.purchase.json; step 2: test_data/TD-TC-026095.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026096 |  | PASS | step 1: test_data/TD-TC-026096.step1.purchase.json; step 2: test_data/TD-TC-026096.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026097 |  | PASS | step 1: test_data/TD-TC-026097.step1.purchase.json; step 2: test_data/TD-TC-026097.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026098 |  | PASS | step 1: test_data/TD-TC-026098.step1.purchase.json; step 2: test_data/TD-TC-026098.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026099 |  | PASS | step 1: test_data/TD-TC-026099.step1.purchase.json; step 2: test_data/TD-TC-026099.step2.timeout-reversal.json; step 3: test_data/TD-TC-026099.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026100 |  | PASS | step 1: test_data/TD-TC-026100.step1.purchase.json; step 2: test_data/TD-TC-026100.step2.timeout-reversal.json; step 3: test_data/TD-TC-026100.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026101 |  | PASS | step 1: test_data/TD-TC-026101.step1.purchase.json; step 2: test_data/TD-TC-026101.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026102 |  | PASS | step 1: test_data/TD-TC-026102.step1.purchase.json; step 2: test_data/TD-TC-026102.step2.timeout-reversal.json; step 3: test_data/TD-TC-026102.step3.timeout-reversal.json; step 4: test_data/TD-TC-026102.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026103 |  | PASS | step 1: test_data/TD-TC-026103.step1.purchase.json; step 2: test_data/TD-TC-026103.step2.reversal.json; step 3: test_data/TD-TC-026103.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026104 |  | PASS | step 1: test_data/TD-TC-026104.step1.purchase.json; step 2: test_data/TD-TC-026104.step2.timeout-reversal.json; step 3: test_data/TD-TC-026104.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026105 |  | PASS | step 1: test_data/TD-TC-026105.step1.purchase.json; step 2: test_data/TD-TC-026105.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026107 |  | PASS | test_data/TD-TC-026107.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026108 |  | PASS | test_data/TD-TC-026108.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026110 |  | PASS | test_data/TD-TC-026110.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026111 |  | PASS | test_data/TD-TC-026111.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026112 |  | PASS | test_data/TD-TC-026112.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026113 |  | PASS | test_data/TD-TC-026113.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026115 |  | PASS | test_data/TD-TC-026115.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026116 |  | PASS | test_data/TD-TC-026116.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026117 |  | PASS | test_data/TD-TC-026117.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026118 |  | PASS | test_data/TD-TC-026118.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026119 |  | PASS | test_data/TD-TC-026119.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026121 |  | PASS | test_data/TD-TC-026121.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026122 |  | PASS | test_data/TD-TC-026122.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026129 |  | PASS | test_data/TD-TC-026129.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026130 |  | PASS | test_data/TD-TC-026130.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026131 |  | PASS | test_data/TD-TC-026131.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026132 |  | PASS | test_data/TD-TC-026132.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026133 |  | PASS | test_data/TD-TC-026133.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026134 |  | PASS | step 1: test_data/TD-TC-026134.step1.purchase.json; step 2: test_data/TD-TC-026134.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026135 |  | PASS | step 1: test_data/TD-TC-026135.step1.purchase.json; step 2: test_data/TD-TC-026135.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026136 |  | PASS | step 1: test_data/TD-TC-026136.step1.purchase.json; step 2: test_data/TD-TC-026136.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026137 |  | PASS | step 1: test_data/TD-TC-026137.step1.purchase.json; step 2: test_data/TD-TC-026137.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026138 |  | PASS | step 1: test_data/TD-TC-026138.step1.purchase.json; step 2: test_data/TD-TC-026138.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026139 |  | PASS | step 1: test_data/TD-TC-026139.step1.purchase.json; step 2: test_data/TD-TC-026139.step2.timeout-reversal.json; step 3: test_data/TD-TC-026139.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026140 |  | PASS | step 1: test_data/TD-TC-026140.step1.purchase.json; step 2: test_data/TD-TC-026140.step2.timeout-reversal.json; step 3: test_data/TD-TC-026140.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026141 |  | PASS | step 1: test_data/TD-TC-026141.step1.purchase.json; step 2: test_data/TD-TC-026141.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026142 |  | PASS | step 1: test_data/TD-TC-026142.step1.purchase.json; step 2: test_data/TD-TC-026142.step2.timeout-reversal.json; step 3: test_data/TD-TC-026142.step3.timeout-reversal.json; step 4: test_data/TD-TC-026142.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026143 |  | PASS | step 1: test_data/TD-TC-026143.step1.purchase.json; step 2: test_data/TD-TC-026143.step2.reversal.json; step 3: test_data/TD-TC-026143.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026144 |  | PASS | step 1: test_data/TD-TC-026144.step1.purchase.json; step 2: test_data/TD-TC-026144.step2.timeout-reversal.json; step 3: test_data/TD-TC-026144.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026145 |  | PASS | step 1: test_data/TD-TC-026145.step1.purchase.json; step 2: test_data/TD-TC-026145.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026147 |  | PASS | test_data/TD-TC-026147.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026148 |  | PASS | test_data/TD-TC-026148.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-026150 |  | PASS | test_data/TD-TC-026150.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026027 |  | PASS | test_data/TD-TC-026027.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026028 |  | PASS | test_data/TD-TC-026028.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026029 |  | PASS | test_data/TD-TC-026029.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026031 |  | PASS | test_data/TD-TC-026031.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026032 |  | PASS | test_data/TD-TC-026032.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026033 |  | PASS | test_data/TD-TC-026033.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026034 |  | PASS | test_data/TD-TC-026034.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026035 |  | PASS | test_data/TD-TC-026035.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026037 |  | PASS | test_data/TD-TC-026037.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026038 |  | PASS | test_data/TD-TC-026038.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026045 |  | PASS | test_data/TD-TC-026045.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026046 |  | PASS | test_data/TD-TC-026046.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026047 |  | PASS | test_data/TD-TC-026047.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026048 |  | PASS | test_data/TD-TC-026048.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026049 |  | PASS | test_data/TD-TC-026049.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026050 |  | PASS | test_data/TD-TC-026050.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026051 |  | PASS | test_data/TD-TC-026051.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026052 |  | PASS | step 1: test_data/TD-TC-026052.step1.purchase.json; step 2: test_data/TD-TC-026052.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026053 |  | PASS | step 1: test_data/TD-TC-026053.step1.purchase.json; step 2: test_data/TD-TC-026053.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026054 |  | PASS | step 1: test_data/TD-TC-026054.step1.purchase.json; step 2: test_data/TD-TC-026054.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026055 |  | PASS | step 1: test_data/TD-TC-026055.step1.purchase.json; step 2: test_data/TD-TC-026055.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026056 |  | PASS | step 1: test_data/TD-TC-026056.step1.purchase.json; step 2: test_data/TD-TC-026056.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026057 |  | PASS | step 1: test_data/TD-TC-026057.step1.purchase.json; step 2: test_data/TD-TC-026057.step2.timeout-reversal.json; step 3: test_data/TD-TC-026057.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026058 |  | PASS | step 1: test_data/TD-TC-026058.step1.purchase.json; step 2: test_data/TD-TC-026058.step2.timeout-reversal.json; step 3: test_data/TD-TC-026058.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026059 |  | PASS | step 1: test_data/TD-TC-026059.step1.purchase.json; step 2: test_data/TD-TC-026059.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026060 |  | PASS | step 1: test_data/TD-TC-026060.step1.purchase.json; step 2: test_data/TD-TC-026060.step2.timeout-reversal.json; step 3: test_data/TD-TC-026060.step3.timeout-reversal.json; step 4: test_data/TD-TC-026060.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026061 |  | PASS | step 1: test_data/TD-TC-026061.step1.purchase.json; step 2: test_data/TD-TC-026061.step2.reversal.json; step 3: test_data/TD-TC-026061.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026062 |  | PASS | step 1: test_data/TD-TC-026062.step1.purchase.json; step 2: test_data/TD-TC-026062.step2.timeout-reversal.json; step 3: test_data/TD-TC-026062.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026063 |  | PASS | step 1: test_data/TD-TC-026063.step1.purchase.json; step 2: test_data/TD-TC-026063.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026066 |  | PASS | test_data/TD-TC-026066.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026068 |  | PASS | test_data/TD-TC-026068.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026069 |  | PASS | test_data/TD-TC-026069.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026070 |  | PASS | test_data/TD-TC-026070.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-026071 |  | PASS | test_data/TD-TC-026071.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026212 |  | PASS | test_data/TD-TC-026212.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026213 |  | PASS | test_data/TD-TC-026213.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026214 |  | PASS | test_data/TD-TC-026214.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026215 |  | PASS | step 1: test_data/TD-TC-026215.step1.return.json; step 2: test_data/TD-TC-026215.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026216 |  | PASS | step 1: test_data/TD-TC-026216.step1.return.json; step 2: test_data/TD-TC-026216.step2.void-return.json; step 3: test_data/TD-TC-026216.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026217 |  | PASS | step 1: test_data/TD-TC-026217.step1.return.json; step 2: test_data/TD-TC-026217.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026218 |  | PASS | test_data/TD-TC-026218.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-026219 |  | PASS | test_data/TD-TC-026219.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-026220 |  | PASS | test_data/TD-TC-026220.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-026221 |  | PASS | test_data/TD-TC-026221.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-026222 |  | PASS | step 1: test_data/TD-TC-026222.step1.return.json; step 2: test_data/TD-TC-026222.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-026223 |  | PASS | step 1: test_data/TD-TC-026223.step1.return.json; step 2: test_data/TD-TC-026223.step2.void-return.json; step 3: test_data/TD-TC-026223.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-026224 |  | PASS | step 1: test_data/TD-TC-026224.step1.return.json; step 2: test_data/TD-TC-026224.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-026225 |  | PASS | test_data/TD-TC-026225.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-026205 |  | PASS | test_data/TD-TC-026205.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-026206 |  | PASS | test_data/TD-TC-026206.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-026207 |  | PASS | test_data/TD-TC-026207.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-026208 |  | PASS | step 1: test_data/TD-TC-026208.step1.return.json; step 2: test_data/TD-TC-026208.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-026209 |  | PASS | step 1: test_data/TD-TC-026209.step1.return.json; step 2: test_data/TD-TC-026209.step2.void-return.json; step 3: test_data/TD-TC-026209.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-026210 |  | PASS | step 1: test_data/TD-TC-026210.step1.return.json; step 2: test_data/TD-TC-026210.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-2CCB09EF | BUYPASS ATL105 Jeanie Direct Debit | TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-2CCB09EF — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Jeanie Direct Debit
Segment `UNMAPPED` · Source page 513 · Derivation `business_requirement`

- **TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026169** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-026169 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026169.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026170** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-026170 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026170.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026171** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-026171 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026171.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026172** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-026172 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026172.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026173** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-026173 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026173.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026173.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-026173.step2.cancellation.json`
  - **TC-026174** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-026174 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026174.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026174.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026174.step2.completion.json`
  - **TC-026175** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-026175 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026175.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026175.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026175.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-026175.step3.reversal.json`
  - **TC-026176** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-026176 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026176.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026176.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026176.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026176.step3.timeout-reversal.json`
  - **TC-026177** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-026177 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026177.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026177.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026177.step2.completion.json`
  - **TC-026178** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-026178 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026178.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026178.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026178.step2.completion.json`
  - **TC-026179** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-026179 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026179.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026179.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-026179.step2.cancellation.json`
  - **TC-026180** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-026180 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026180.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026180.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-026180.step2.split-tender.json`
  - **TC-026181** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-026181 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026181.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026181.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-026181.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-026181.step3.cancellation.json`
  - **TC-026182** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-026182 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026182.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026182.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-026182.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026182.step3.totals.json`
  - **TC-026183** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-026183 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026183.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026183.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026183.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026183.step3.totals.json`
  - **TC-026184** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-026184 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026184.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026184.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026184.step2.totals.json`
  - **TC-026185** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-026185 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026185.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026185.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026185.step2.completion.json`
  - **TC-026186** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-026186 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026186.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026187** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-026187 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026187.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026188** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-026188 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026188.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026189** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-026189 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026189.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026190** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-026190 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026190.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026191** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-026191 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026191.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026191.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-026191.step2.cancellation.json`
  - **TC-026192** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-026192 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026192.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026192.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026192.step2.completion.json`
  - **TC-026193** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-026193 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026193.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026193.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026193.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-026193.step3.reversal.json`
  - **TC-026194** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-026194 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026194.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026194.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026194.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026194.step3.timeout-reversal.json`
  - **TC-026195** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-026195 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026195.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026195.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026195.step2.completion.json`
  - **TC-026196** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-026196 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026196.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026196.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026196.step2.completion.json`
  - **TC-026197** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-026197 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026197.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026197.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-026197.step2.cancellation.json`
  - **TC-026198** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-026198 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026198.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026198.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-026198.step2.split-tender.json`
  - **TC-026199** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-026199 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026199.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026199.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-026199.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-026199.step3.cancellation.json`
  - **TC-026200** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-026200 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026200.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026200.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-026200.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026200.step3.totals.json`
  - **TC-026201** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-026201 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026201.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026201.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026201.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026201.step3.totals.json`
  - **TC-026202** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-026202 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026202.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026202.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026202.step2.totals.json`
  - **TC-026203** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-026203 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026203.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026203.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026203.step2.completion.json`
  - **TC-026204** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-026204 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026204.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026241** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-026241 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026241.json` — 3 segments, 21 elements (8 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = ` (deliberate_violation, pNone); `100.SegmentLength = 141` (spec_derived, pNone)
- **TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026151** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Magnetic Stripe — TC-026151 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026151.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026152** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Magnetic Stripe — TC-026152 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026152.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026153** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Magnetic Stripe — TC-026153 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026153.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026154** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Magnetic Stripe — TC-026154 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026154.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026155** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Magnetic Stripe — TC-026155 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026155.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026155.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-026155.step2.cancellation.json`
  - **TC-026156** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Magnetic Stripe — TC-026156 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026156.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026156.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026156.step2.completion.json`
  - **TC-026157** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Magnetic Stripe — TC-026157 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026157.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026157.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026157.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-026157.step3.reversal.json`
  - **TC-026158** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Magnetic Stripe — TC-026158 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026158.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026158.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026158.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026158.step3.timeout-reversal.json`
  - **TC-026159** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Magnetic Stripe — TC-026159 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026159.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026159.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026159.step2.completion.json`
  - **TC-026160** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Magnetic Stripe — TC-026160 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026160.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026160.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026160.step2.completion.json`
  - **TC-026161** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Magnetic Stripe — TC-026161 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026161.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026161.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-026161.step2.cancellation.json`
  - **TC-026162** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Magnetic Stripe — TC-026162 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026162.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026162.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-026162.step2.split-tender.json`
  - **TC-026163** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Magnetic Stripe — TC-026163 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026163.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026163.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-026163.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-026163.step3.cancellation.json`
  - **TC-026164** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Magnetic Stripe — TC-026164 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026164.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026164.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-026164.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026164.step3.totals.json`
  - **TC-026165** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Magnetic Stripe — TC-026165 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026165.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026165.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026165.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026165.step3.totals.json`
  - **TC-026166** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Magnetic Stripe — TC-026166 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026166.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026166.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026166.step2.totals.json`
  - **TC-026167** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Magnetic Stripe — TC-026167 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026167.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-026167.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-026167.step2.completion.json`
  - **TC-026243** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Magnetic Stripe — TC-026243 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026243.json` — 3 segments, 21 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.AccountNumber = AAAAAAAAAAAAAAAAAAAAAAAAA` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone)
  - **TC-026244** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Magnetic Stripe — TC-026244 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026244.json` — 3 segments, 21 elements (8 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 132` (spec_derived, pNone)
- **TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026231** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Contactless Magnetic Stripe — TC-026231 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026231.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-026232** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Contactless Magnetic Stripe — TC-026232 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026232.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-026233** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Contactless Magnetic Stripe — TC-026233 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026233.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-026234** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Contactless Magnetic Stripe — TC-026234 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026234.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-026234.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026234.step2.totals.json`
  - **TC-026235** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Contactless Magnetic Stripe — TC-026235 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026235.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026236** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-026236 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026236.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-026237** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-026237 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026237.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-026238** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-026238 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026238.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-026239** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-026239 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026239.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-026239.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026239.step2.totals.json`
  - **TC-026240** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-026240 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026240.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026226** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Magnetic Stripe — TC-026226 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026226.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-026227** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Magnetic Stripe — TC-026227 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026227.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-026228** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Magnetic Stripe — TC-026228 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026228.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-026229** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Magnetic Stripe — TC-026229 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026229.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-026229.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026229.step2.totals.json`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026072** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026072 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026072.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026073** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026073 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026073.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026074** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026074 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026074.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026076** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026076 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026076.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026077** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026077 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026077.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026078** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026078 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026078.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026079** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026079 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026079.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026080** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026080 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026080.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026082** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026082 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026082.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026083** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026083 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026083.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026090** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026090 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026090.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026091** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026091 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026091.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026092** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026092 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026092.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026093** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026093 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026093.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026094** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026094 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026094.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026094.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026094.step2.reversal.json`
  - **TC-026095** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026095 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026095.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026095.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026095.step2.timeout-reversal.json`
  - **TC-026096** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026096 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026096.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026096.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-026096.step2.void.json`
  - **TC-026097** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026097 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026097.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026097.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026097.step2.timeout-reversal.json`
  - **TC-026098** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026098 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026098.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026098.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-026098.step2.split-tender.json`
  - **TC-026099** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026099 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026099.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026099.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026099.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026099.step3.timeout-reversal.json`
  - **TC-026100** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026100 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026100.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026100.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026100.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-026100.step3.purchase.json`
  - **TC-026101** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026101 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026101.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026101.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026101.step2.timeout-reversal.json`
  - **TC-026102** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026102 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026102.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026102.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026102.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026102.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026102.step4.timeout-reversal.json`
  - **TC-026103** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026103 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026103.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026103.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026103.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026103.step3.totals.json`
  - **TC-026104** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026104 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026104.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026104.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026104.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026104.step3.totals.json`
  - **TC-026105** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026105 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026105.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026105.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026105.step2.totals.json`
  - **TC-026107** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026107 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026107.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026108** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026108 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026108.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026110** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-026110 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026110.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026111** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026111 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026111.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026112** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026112 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026112.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026113** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026113 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026113.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026115** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026115 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026115.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026116** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026116 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026116.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026117** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026117 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026117.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026118** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026118 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026118.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026119** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026119 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026119.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026121** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026121 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026121.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026122** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026122 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026122.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026129** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026129 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026129.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026130** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026130 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026130.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026131** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026131 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026131.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026132** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026132 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026132.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026133** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026133 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026133.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026134** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026134 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026134.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026134.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026134.step2.reversal.json`
  - **TC-026135** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026135 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026135.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026135.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026135.step2.timeout-reversal.json`
  - **TC-026136** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026136 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026136.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026136.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-026136.step2.void.json`
  - **TC-026137** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026137 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026137.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026137.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026137.step2.timeout-reversal.json`
  - **TC-026138** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026138 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026138.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026138.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-026138.step2.split-tender.json`
  - **TC-026139** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026139 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026139.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026139.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026139.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026139.step3.timeout-reversal.json`
  - **TC-026140** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026140 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026140.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026140.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026140.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-026140.step3.purchase.json`
  - **TC-026141** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026141 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026141.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026141.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026141.step2.timeout-reversal.json`
  - **TC-026142** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026142 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026142.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026142.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026142.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026142.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026142.step4.timeout-reversal.json`
  - **TC-026143** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026143 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026143.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026143.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026143.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026143.step3.totals.json`
  - **TC-026144** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026144 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026144.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026144.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026144.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026144.step3.totals.json`
  - **TC-026145** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026145 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026145.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026145.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026145.step2.totals.json`
  - **TC-026147** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026147 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026147.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026148** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026148 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026148.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026150** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-026150 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026150.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_5542** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026027** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026027 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026027.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026028** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026028 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026028.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026029** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026029 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026029.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026031** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026031 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026031.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026032** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026032 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026032.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026033** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026033 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026033.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026034** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026034 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026034.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026035** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026035 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026035.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026037** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026037 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026037.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026038** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026038 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026038.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026045** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026045 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026045.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026046** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026046 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026046.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026047** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026047 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026047.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026048** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026048 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026048.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026049** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026049 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026049.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026050** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026050 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026050.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026051** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026051 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026051.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026052** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026052 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026052.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026052.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026052.step2.reversal.json`
  - **TC-026053** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026053 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026053.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026053.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026053.step2.timeout-reversal.json`
  - **TC-026054** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026054 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026054.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026054.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-026054.step2.void.json`
  - **TC-026055** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026055 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026055.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026055.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026055.step2.timeout-reversal.json`
  - **TC-026056** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026056 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026056.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026056.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-026056.step2.split-tender.json`
  - **TC-026057** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026057 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026057.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026057.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026057.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026057.step3.timeout-reversal.json`
  - **TC-026058** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026058 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026058.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026058.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026058.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-026058.step3.purchase.json`
  - **TC-026059** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026059 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026059.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026059.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026059.step2.timeout-reversal.json`
  - **TC-026060** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026060 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026060.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026060.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026060.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026060.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026060.step4.timeout-reversal.json`
  - **TC-026061** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026061 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026061.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026061.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026061.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026061.step3.totals.json`
  - **TC-026062** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026062 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026062.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026062.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-026062.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026062.step3.totals.json`
  - **TC-026063** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026063 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026063.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-026063.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026063.step2.totals.json`
  - **TC-026066** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026066 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026066.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026068** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026068 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026068.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026069** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026069 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026069.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026070** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026070 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026070.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026071** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe — TC-026071 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026071.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026212** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-026212 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026212.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026213** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-026213 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026213.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026214** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-026214 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026214.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026215** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-026215 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026215.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026215.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-026215.step2.void-return.json`
  - **TC-026216** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-026216 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026216.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026216.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-026216.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026216.step3.totals.json`
  - **TC-026217** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-026217 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026217.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026217.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026217.step2.totals.json`
  - **TC-026218** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-026218 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026218.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026219** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-026219 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026219.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026220** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-026220 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026220.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026221** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-026221 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026221.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026222** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-026222 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026222.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026222.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-026222.step2.void-return.json`
  - **TC-026223** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-026223 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026223.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026223.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-026223.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026223.step3.totals.json`
  - **TC-026224** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-026224 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026224.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026224.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026224.step2.totals.json`
  - **TC-026225** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-026225 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026225.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026205** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Magnetic Stripe — TC-026205 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026205.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026206** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Magnetic Stripe — TC-026206 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026206.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026207** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Magnetic Stripe — TC-026207 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026207.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026208** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Magnetic Stripe — TC-026208 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026208.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026208.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-026208.step2.void-return.json`
  - **TC-026209** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Magnetic Stripe — TC-026209 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026209.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026209.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-026209.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-026209.step3.totals.json`
  - **TC-026210** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Magnetic Stripe — TC-026210 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026210.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026210.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026210.step2.totals.json`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-JEANIE_DIRECT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Jeanie Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
