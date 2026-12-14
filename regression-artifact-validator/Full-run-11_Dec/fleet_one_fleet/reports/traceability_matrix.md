# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-26f984cc86` · Filter `full-atl105` · Selection `{"network": ["FLEET_ONE"], "platform": ["BUYPASS"], "program": ["FLEET"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T15:42:50.551085+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T15:42:52.260981+00:00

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
| Total scenarios / test cases | 88 / 177 |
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
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025967 |  | PASS | test_data/TD-TC-025967.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025968 |  | PASS | test_data/TD-TC-025968.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025969 |  | PASS | step 1: test_data/TD-TC-025969.step1.auth-only.json; step 2: test_data/TD-TC-025969.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025970 |  | PASS | step 1: test_data/TD-TC-025970.step1.auth-only.json; step 2: test_data/TD-TC-025970.step2.completion.json; step 3: test_data/TD-TC-025970.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025971 |  | PASS | step 1: test_data/TD-TC-025971.step1.auth-only.json; step 2: test_data/TD-TC-025971.step2.completion.json; step 3: test_data/TD-TC-025971.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025972 |  | PASS | step 1: test_data/TD-TC-025972.step1.auth-only.json; step 2: test_data/TD-TC-025972.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025973 |  | PASS | step 1: test_data/TD-TC-025973.step1.auth-only.json; step 2: test_data/TD-TC-025973.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025974 |  | PASS | step 1: test_data/TD-TC-025974.step1.auth-only.json; step 2: test_data/TD-TC-025974.step2.completion.json; step 3: test_data/TD-TC-025974.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025975 |  | PASS | step 1: test_data/TD-TC-025975.step1.auth-only.json; step 2: test_data/TD-TC-025975.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025976 |  | PASS | step 1: test_data/TD-TC-025976.step1.auth-only.json; step 2: test_data/TD-TC-025976.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025977 |  | PASS | test_data/TD-TC-025977.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026022 |  | PASS | test_data/TD-TC-026022.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025990 |  | PASS | test_data/TD-TC-025990.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025991 |  | PASS | test_data/TD-TC-025991.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025992 |  | PASS | step 1: test_data/TD-TC-025992.step1.auth-only.json; step 2: test_data/TD-TC-025992.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025993 |  | PASS | step 1: test_data/TD-TC-025993.step1.auth-only.json; step 2: test_data/TD-TC-025993.step2.completion.json; step 3: test_data/TD-TC-025993.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025994 |  | PASS | step 1: test_data/TD-TC-025994.step1.auth-only.json; step 2: test_data/TD-TC-025994.step2.completion.json; step 3: test_data/TD-TC-025994.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025995 |  | PASS | step 1: test_data/TD-TC-025995.step1.auth-only.json; step 2: test_data/TD-TC-025995.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025996 |  | PASS | step 1: test_data/TD-TC-025996.step1.auth-only.json; step 2: test_data/TD-TC-025996.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025997 |  | PASS | step 1: test_data/TD-TC-025997.step1.auth-only.json; step 2: test_data/TD-TC-025997.step2.completion.json; step 3: test_data/TD-TC-025997.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025998 |  | PASS | step 1: test_data/TD-TC-025998.step1.auth-only.json; step 2: test_data/TD-TC-025998.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025999 |  | PASS | step 1: test_data/TD-TC-025999.step1.auth-only.json; step 2: test_data/TD-TC-025999.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-026000 |  | PASS | test_data/TD-TC-026000.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025955 |  | PASS | test_data/TD-TC-025955.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025956 |  | PASS | test_data/TD-TC-025956.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025957 |  | PASS | step 1: test_data/TD-TC-025957.step1.auth-only.json; step 2: test_data/TD-TC-025957.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025958 |  | PASS | step 1: test_data/TD-TC-025958.step1.auth-only.json; step 2: test_data/TD-TC-025958.step2.completion.json; step 3: test_data/TD-TC-025958.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025959 |  | PASS | step 1: test_data/TD-TC-025959.step1.auth-only.json; step 2: test_data/TD-TC-025959.step2.completion.json; step 3: test_data/TD-TC-025959.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025960 |  | PASS | step 1: test_data/TD-TC-025960.step1.auth-only.json; step 2: test_data/TD-TC-025960.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025961 |  | PASS | step 1: test_data/TD-TC-025961.step1.auth-only.json; step 2: test_data/TD-TC-025961.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025962 |  | PASS | step 1: test_data/TD-TC-025962.step1.auth-only.json; step 2: test_data/TD-TC-025962.step2.completion.json; step 3: test_data/TD-TC-025962.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025963 |  | PASS | step 1: test_data/TD-TC-025963.step1.auth-only.json; step 2: test_data/TD-TC-025963.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025965 |  | PASS | step 1: test_data/TD-TC-025965.step1.auth-only.json; step 2: test_data/TD-TC-025965.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request | TC-026025 |  | PASS | test_data/TD-TC-026025.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MANUAL | business_scenario | request | TC-025978 |  | PASS | test_data/TD-TC-025978.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MANUAL | business_scenario | request | TC-025979 |  | PASS | test_data/TD-TC-025979.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MANUAL | business_scenario | request | TC-025980 |  | PASS | step 1: test_data/TD-TC-025980.step1.auth-only.json; step 2: test_data/TD-TC-025980.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MANUAL | business_scenario | request | TC-025981 |  | PASS | step 1: test_data/TD-TC-025981.step1.auth-only.json; step 2: test_data/TD-TC-025981.step2.completion.json; step 3: test_data/TD-TC-025981.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MANUAL | business_scenario | request | TC-025982 |  | PASS | step 1: test_data/TD-TC-025982.step1.auth-only.json; step 2: test_data/TD-TC-025982.step2.completion.json; step 3: test_data/TD-TC-025982.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MANUAL | business_scenario | request | TC-025983 |  | PASS | step 1: test_data/TD-TC-025983.step1.auth-only.json; step 2: test_data/TD-TC-025983.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MANUAL | business_scenario | request | TC-025984 |  | PASS | step 1: test_data/TD-TC-025984.step1.auth-only.json; step 2: test_data/TD-TC-025984.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MANUAL | business_scenario | request | TC-025985 |  | PASS | step 1: test_data/TD-TC-025985.step1.auth-only.json; step 2: test_data/TD-TC-025985.step2.completion.json; step 3: test_data/TD-TC-025985.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MANUAL | business_scenario | request | TC-025986 |  | PASS | step 1: test_data/TD-TC-025986.step1.auth-only.json; step 2: test_data/TD-TC-025986.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MANUAL | business_scenario | request | TC-025988 |  | PASS | step 1: test_data/TD-TC-025988.step1.auth-only.json; step 2: test_data/TD-TC-025988.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MANUAL | business_scenario | request | TC-025989 |  | PASS | test_data/TD-TC-025989.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request | TC-026024 |  | PASS | test_data/TD-TC-026024.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025844 |  | PASS | test_data/TD-TC-025844.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025846 |  | PASS | test_data/TD-TC-025846.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025847 |  | PASS | test_data/TD-TC-025847.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025848 |  | PASS | test_data/TD-TC-025848.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025849 |  | PASS | test_data/TD-TC-025849.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025851 |  | PASS | test_data/TD-TC-025851.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025852 |  | PASS | test_data/TD-TC-025852.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025857 |  | PASS | test_data/TD-TC-025857.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025858 |  | PASS | test_data/TD-TC-025858.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025859 |  | PASS | test_data/TD-TC-025859.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025860 |  | PASS | test_data/TD-TC-025860.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025863 |  | PASS | step 1: test_data/TD-TC-025863.step1.purchase.json; step 2: test_data/TD-TC-025863.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025864 |  | PASS | step 1: test_data/TD-TC-025864.step1.purchase.json; step 2: test_data/TD-TC-025864.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025865 |  | PASS | step 1: test_data/TD-TC-025865.step1.purchase.json; step 2: test_data/TD-TC-025865.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025866 |  | PASS | step 1: test_data/TD-TC-025866.step1.purchase.json; step 2: test_data/TD-TC-025866.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025867 |  | PASS | step 1: test_data/TD-TC-025867.step1.purchase.json; step 2: test_data/TD-TC-025867.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025868 |  | PASS | step 1: test_data/TD-TC-025868.step1.purchase.json; step 2: test_data/TD-TC-025868.step2.timeout-reversal.json; step 3: test_data/TD-TC-025868.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025869 |  | PASS | step 1: test_data/TD-TC-025869.step1.purchase.json; step 2: test_data/TD-TC-025869.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025870 |  | PASS | step 1: test_data/TD-TC-025870.step1.purchase.json; step 2: test_data/TD-TC-025870.step2.timeout-reversal.json; step 3: test_data/TD-TC-025870.step3.timeout-reversal.json; step 4: test_data/TD-TC-025870.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025871 |  | PASS | step 1: test_data/TD-TC-025871.step1.purchase.json; step 2: test_data/TD-TC-025871.step2.reversal.json; step 3: test_data/TD-TC-025871.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025872 |  | PASS | step 1: test_data/TD-TC-025872.step1.purchase.json; step 2: test_data/TD-TC-025872.step2.timeout-reversal.json; step 3: test_data/TD-TC-025872.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025873 |  | PASS | step 1: test_data/TD-TC-025873.step1.purchase.json; step 2: test_data/TD-TC-025873.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025876 |  | PASS | test_data/TD-TC-025876.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025877 |  | PASS | test_data/TD-TC-025877.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025879 |  | PASS | test_data/TD-TC-025879.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025918 |  | PASS | test_data/TD-TC-025918.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025920 |  | PASS | test_data/TD-TC-025920.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025921 |  | PASS | test_data/TD-TC-025921.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025922 |  | PASS | test_data/TD-TC-025922.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025923 |  | PASS | test_data/TD-TC-025923.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025925 |  | PASS | test_data/TD-TC-025925.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025926 |  | PASS | test_data/TD-TC-025926.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025931 |  | PASS | test_data/TD-TC-025931.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025932 |  | PASS | test_data/TD-TC-025932.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025933 |  | PASS | test_data/TD-TC-025933.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025934 |  | PASS | test_data/TD-TC-025934.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025937 |  | PASS | test_data/TD-TC-025937.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025938 |  | PASS | step 1: test_data/TD-TC-025938.step1.purchase.json; step 2: test_data/TD-TC-025938.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025939 |  | PASS | step 1: test_data/TD-TC-025939.step1.purchase.json; step 2: test_data/TD-TC-025939.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025940 |  | PASS | step 1: test_data/TD-TC-025940.step1.purchase.json; step 2: test_data/TD-TC-025940.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025941 |  | PASS | step 1: test_data/TD-TC-025941.step1.purchase.json; step 2: test_data/TD-TC-025941.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025942 |  | PASS | step 1: test_data/TD-TC-025942.step1.purchase.json; step 2: test_data/TD-TC-025942.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025943 |  | PASS | step 1: test_data/TD-TC-025943.step1.purchase.json; step 2: test_data/TD-TC-025943.step2.timeout-reversal.json; step 3: test_data/TD-TC-025943.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025944 |  | PASS | step 1: test_data/TD-TC-025944.step1.purchase.json; step 2: test_data/TD-TC-025944.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025945 |  | PASS | step 1: test_data/TD-TC-025945.step1.purchase.json; step 2: test_data/TD-TC-025945.step2.timeout-reversal.json; step 3: test_data/TD-TC-025945.step3.timeout-reversal.json; step 4: test_data/TD-TC-025945.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025946 |  | PASS | step 1: test_data/TD-TC-025946.step1.purchase.json; step 2: test_data/TD-TC-025946.step2.reversal.json; step 3: test_data/TD-TC-025946.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025947 |  | PASS | step 1: test_data/TD-TC-025947.step1.purchase.json; step 2: test_data/TD-TC-025947.step2.timeout-reversal.json; step 3: test_data/TD-TC-025947.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025948 |  | PASS | step 1: test_data/TD-TC-025948.step1.purchase.json; step 2: test_data/TD-TC-025948.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025951 |  | PASS | test_data/TD-TC-025951.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025952 |  | PASS | test_data/TD-TC-025952.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025954 |  | PASS | test_data/TD-TC-025954.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025799 |  | PASS | test_data/TD-TC-025799.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025801 |  | PASS | test_data/TD-TC-025801.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025802 |  | PASS | test_data/TD-TC-025802.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025803 |  | PASS | test_data/TD-TC-025803.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025804 |  | PASS | test_data/TD-TC-025804.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025806 |  | PASS | test_data/TD-TC-025806.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025807 |  | PASS | test_data/TD-TC-025807.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025813 |  | PASS | test_data/TD-TC-025813.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025814 |  | PASS | test_data/TD-TC-025814.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025815 |  | PASS | test_data/TD-TC-025815.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025816 |  | PASS | test_data/TD-TC-025816.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025817 |  | PASS | test_data/TD-TC-025817.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025820 |  | PASS | test_data/TD-TC-025820.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025821 |  | PASS | test_data/TD-TC-025821.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025822 |  | PASS | step 1: test_data/TD-TC-025822.step1.purchase.json; step 2: test_data/TD-TC-025822.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025823 |  | PASS | step 1: test_data/TD-TC-025823.step1.purchase.json; step 2: test_data/TD-TC-025823.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025824 |  | PASS | step 1: test_data/TD-TC-025824.step1.purchase.json; step 2: test_data/TD-TC-025824.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025825 |  | PASS | step 1: test_data/TD-TC-025825.step1.purchase.json; step 2: test_data/TD-TC-025825.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025826 |  | PASS | step 1: test_data/TD-TC-025826.step1.purchase.json; step 2: test_data/TD-TC-025826.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025827 |  | PASS | step 1: test_data/TD-TC-025827.step1.purchase.json; step 2: test_data/TD-TC-025827.step2.timeout-reversal.json; step 3: test_data/TD-TC-025827.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025828 |  | PASS | step 1: test_data/TD-TC-025828.step1.purchase.json; step 2: test_data/TD-TC-025828.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025829 |  | PASS | step 1: test_data/TD-TC-025829.step1.purchase.json; step 2: test_data/TD-TC-025829.step2.timeout-reversal.json; step 3: test_data/TD-TC-025829.step3.timeout-reversal.json; step 4: test_data/TD-TC-025829.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025830 |  | PASS | step 1: test_data/TD-TC-025830.step1.purchase.json; step 2: test_data/TD-TC-025830.step2.reversal.json; step 3: test_data/TD-TC-025830.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025831 |  | PASS | step 1: test_data/TD-TC-025831.step1.purchase.json; step 2: test_data/TD-TC-025831.step2.timeout-reversal.json; step 3: test_data/TD-TC-025831.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025832 |  | PASS | step 1: test_data/TD-TC-025832.step1.purchase.json; step 2: test_data/TD-TC-025832.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025836 |  | PASS | test_data/TD-TC-025836.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025838 |  | PASS | test_data/TD-TC-025838.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025839 |  | PASS | test_data/TD-TC-025839.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025840 |  | PASS | test_data/TD-TC-025840.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025841 |  | PASS | test_data/TD-TC-025841.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025842 |  | PASS | test_data/TD-TC-025842.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025843 |  | PASS | test_data/TD-TC-025843.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL | business_scenario | request | TC-025880 |  | PASS | test_data/TD-TC-025880.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL | business_scenario | request | TC-025882 |  | PASS | test_data/TD-TC-025882.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL | business_scenario | request | TC-025883 |  | PASS | test_data/TD-TC-025883.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL | business_scenario | request | TC-025884 |  | PASS | test_data/TD-TC-025884.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL | business_scenario | request | TC-025885 |  | PASS | test_data/TD-TC-025885.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL | business_scenario | request | TC-025887 |  | PASS | test_data/TD-TC-025887.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL | business_scenario | request | TC-025888 |  | PASS | test_data/TD-TC-025888.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL | business_scenario | request | TC-025894 |  | PASS | test_data/TD-TC-025894.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL | business_scenario | request | TC-025895 |  | PASS | test_data/TD-TC-025895.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL | business_scenario | request | TC-025896 |  | PASS | test_data/TD-TC-025896.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL | business_scenario | request | TC-025897 |  | PASS | test_data/TD-TC-025897.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL | business_scenario | request | TC-025900 |  | PASS | test_data/TD-TC-025900.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL | business_scenario | request | TC-025901 |  | PASS | step 1: test_data/TD-TC-025901.step1.purchase.json; step 2: test_data/TD-TC-025901.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL | business_scenario | request | TC-025902 |  | PASS | step 1: test_data/TD-TC-025902.step1.purchase.json; step 2: test_data/TD-TC-025902.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL | business_scenario | request | TC-025903 |  | PASS | step 1: test_data/TD-TC-025903.step1.purchase.json; step 2: test_data/TD-TC-025903.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL | business_scenario | request | TC-025904 |  | PASS | step 1: test_data/TD-TC-025904.step1.purchase.json; step 2: test_data/TD-TC-025904.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL | business_scenario | request | TC-025905 |  | PASS | step 1: test_data/TD-TC-025905.step1.purchase.json; step 2: test_data/TD-TC-025905.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL | business_scenario | request | TC-025906 |  | PASS | step 1: test_data/TD-TC-025906.step1.purchase.json; step 2: test_data/TD-TC-025906.step2.timeout-reversal.json; step 3: test_data/TD-TC-025906.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL | business_scenario | request | TC-025907 |  | PASS | step 1: test_data/TD-TC-025907.step1.purchase.json; step 2: test_data/TD-TC-025907.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL | business_scenario | request | TC-025908 |  | PASS | step 1: test_data/TD-TC-025908.step1.purchase.json; step 2: test_data/TD-TC-025908.step2.timeout-reversal.json; step 3: test_data/TD-TC-025908.step3.timeout-reversal.json; step 4: test_data/TD-TC-025908.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL | business_scenario | request | TC-025909 |  | PASS | step 1: test_data/TD-TC-025909.step1.purchase.json; step 2: test_data/TD-TC-025909.step2.reversal.json; step 3: test_data/TD-TC-025909.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL | business_scenario | request | TC-025910 |  | PASS | step 1: test_data/TD-TC-025910.step1.purchase.json; step 2: test_data/TD-TC-025910.step2.timeout-reversal.json; step 3: test_data/TD-TC-025910.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL | business_scenario | request | TC-025911 |  | PASS | step 1: test_data/TD-TC-025911.step1.purchase.json; step 2: test_data/TD-TC-025911.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL | business_scenario | request | TC-025914 |  | PASS | test_data/TD-TC-025914.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL | business_scenario | request | TC-025915 |  | PASS | test_data/TD-TC-025915.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL | business_scenario | request | TC-025917 |  | PASS | test_data/TD-TC-025917.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026007 |  | PASS | test_data/TD-TC-026007.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026008 |  | PASS | step 1: test_data/TD-TC-026008.step1.return.json; step 2: test_data/TD-TC-026008.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026009 |  | PASS | step 1: test_data/TD-TC-026009.step1.return.json; step 2: test_data/TD-TC-026009.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026010 |  | PASS | step 1: test_data/TD-TC-026010.step1.return.json; step 2: test_data/TD-TC-026010.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-026011 |  | PASS | test_data/TD-TC-026011.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-026017 |  | PASS | test_data/TD-TC-026017.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-026018 |  | PASS | step 1: test_data/TD-TC-026018.step1.return.json; step 2: test_data/TD-TC-026018.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-026019 |  | PASS | step 1: test_data/TD-TC-026019.step1.return.json; step 2: test_data/TD-TC-026019.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-026020 |  | PASS | step 1: test_data/TD-TC-026020.step1.return.json; step 2: test_data/TD-TC-026020.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-026021 |  | PASS | test_data/TD-TC-026021.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-MAGSTRIPE | business_scenario | request | TC-026001 |  | PASS | test_data/TD-TC-026001.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-MAGSTRIPE | business_scenario | request | TC-026002 |  | PASS | step 1: test_data/TD-TC-026002.step1.return.json; step 2: test_data/TD-TC-026002.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-MAGSTRIPE | business_scenario | request | TC-026003 |  | PASS | step 1: test_data/TD-TC-026003.step1.return.json; step 2: test_data/TD-TC-026003.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-MAGSTRIPE | business_scenario | request | TC-026004 |  | PASS | step 1: test_data/TD-TC-026004.step1.return.json; step 2: test_data/TD-TC-026004.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-MAGSTRIPE | business_scenario | request | TC-026006 |  | PASS | step 1: test_data/TD-TC-026006.step1.return.json; step 2: test_data/TD-TC-026006.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-MAGSTRIPE | business_scenario | request | TC-026023 |  | PASS | test_data/TD-TC-026023.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-MAGSTRIPE | business_scenario | request | TC-026026 |  | PASS | test_data/TD-TC-026026.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-MANUAL | business_scenario | request | TC-026012 |  | PASS | test_data/TD-TC-026012.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-MANUAL | business_scenario | request | TC-026013 |  | PASS | step 1: test_data/TD-TC-026013.step1.return.json; step 2: test_data/TD-TC-026013.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-MANUAL | business_scenario | request | TC-026014 |  | PASS | step 1: test_data/TD-TC-026014.step1.return.json; step 2: test_data/TD-TC-026014.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-MANUAL | business_scenario | request | TC-026015 |  | PASS | step 1: test_data/TD-TC-026015.step1.return.json; step 2: test_data/TD-TC-026015.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-MANUAL | business_scenario | request | TC-026016 |  | PASS | test_data/TD-TC-026016.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-3BF57B3B | BUYPASS ATL105 Fleet One Fleet | TS-ATL105-FLEET-FLEET_ONE-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-3BF57B3B — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Fleet One Fleet
Segment `UNMAPPED` · Source page 513 · Derivation `business_requirement`

- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025967** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe — TC-025967 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025967.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025968** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe — TC-025968 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025968.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025969** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe — TC-025969 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025969.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025969.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025969.step2.completion.json`
  - **TC-025970** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe — TC-025970 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025970.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025970.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025970.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-025970.step3.reversal.json`
  - **TC-025971** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe — TC-025971 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025971.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025971.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025971.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025971.step3.timeout-reversal.json`
  - **TC-025972** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe — TC-025972 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025972.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025972.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025972.step2.completion.json`
  - **TC-025973** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe — TC-025973 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025973.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025973.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025973.step2.completion.json`
  - **TC-025974** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe — TC-025974 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025974.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025974.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025974.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025974.step3.totals.json`
  - **TC-025975** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe — TC-025975 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025975.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025975.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025975.step2.totals.json`
  - **TC-025976** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe — TC-025976 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025976.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025976.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025976.step2.completion.json`
  - **TC-025977** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe — TC-025977 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025977.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026022** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe — TC-026022 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026022.json` — 5 segments, 42 elements (20 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3071` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025990** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025990 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025990.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025991** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025991 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025991.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025992** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025992 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025992.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025992.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025992.step2.completion.json`
  - **TC-025993** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025993 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025993.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025993.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025993.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-025993.step3.reversal.json`
  - **TC-025994** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025994 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025994.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025994.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025994.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025994.step3.timeout-reversal.json`
  - **TC-025995** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025995 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025995.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025995.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025995.step2.completion.json`
  - **TC-025996** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025996 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025996.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025996.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025996.step2.completion.json`
  - **TC-025997** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025997 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025997.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025997.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025997.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025997.step3.totals.json`
  - **TC-025998** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025998 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025998.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025998.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025998.step2.totals.json`
  - **TC-025999** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025999 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025999.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025999.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025999.step2.completion.json`
  - **TC-026000** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device — TC-026000 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026000.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025955** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe — TC-025955 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025955.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025956** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe — TC-025956 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025956.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025957** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe — TC-025957 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025957.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025957.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025957.step2.completion.json`
  - **TC-025958** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe — TC-025958 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025958.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025958.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025958.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-025958.step3.reversal.json`
  - **TC-025959** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe — TC-025959 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025959.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025959.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025959.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025959.step3.timeout-reversal.json`
  - **TC-025960** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe — TC-025960 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025960.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025960.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025960.step2.completion.json`
  - **TC-025961** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe — TC-025961 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025961.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025961.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025961.step2.completion.json`
  - **TC-025962** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe — TC-025962 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025962.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025962.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025962.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025962.step3.totals.json`
  - **TC-025963** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe — TC-025963 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025963.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025963.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025963.step2.totals.json`
  - **TC-025965** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe — TC-025965 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025965.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025965.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025965.step2.completion.json`
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026025** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe — TC-026025 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026025.json` — 5 segments, 42 elements (19 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3071` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MANUAL** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025978** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed — TC-025978 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025978.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3071` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025979** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed — TC-025979 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025979.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3071` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025980** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed — TC-025980 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025980.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025980.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025980.step2.completion.json`
  - **TC-025981** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed — TC-025981 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025981.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025981.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025981.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-025981.step3.reversal.json`
  - **TC-025982** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed — TC-025982 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025982.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025982.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025982.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025982.step3.timeout-reversal.json`
  - **TC-025983** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed — TC-025983 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025983.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025983.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025983.step2.completion.json`
  - **TC-025984** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed — TC-025984 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025984.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025984.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025984.step2.completion.json`
  - **TC-025985** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed — TC-025985 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025985.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025985.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025985.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025985.step3.totals.json`
  - **TC-025986** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed — TC-025986 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025986.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025986.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025986.step2.totals.json`
  - **TC-025988** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed — TC-025988 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025988.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025988.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025988.step2.completion.json`
  - **TC-025989** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed — TC-025989 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025989.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3071` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026024** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed — TC-026024 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026024.json` — 5 segments, 42 elements (20 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3071` (spec_derived, pNone); `100.SegmentLength = 081` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEET_ONE-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025844** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025844 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025844.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025846** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025846 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025846.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025847** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025847 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025847.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025848** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025848 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025848.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025849** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025849 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025849.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025851** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025851 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025851.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025852** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025852 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025852.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025857** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025857 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025857.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025858** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025858 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025858.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025859** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025859 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025859.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025860** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025860 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025860.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025863** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025863 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025863.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025863.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025863.step2.reversal.json`
  - **TC-025864** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025864 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025864.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025864.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025864.step2.timeout-reversal.json`
  - **TC-025865** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025865 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025865.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025865.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-025865.step2.void.json`
  - **TC-025866** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025866 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025866.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025866.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025866.step2.timeout-reversal.json`
  - **TC-025867** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025867 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025867.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025867.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-025867.step2.split-tender.json`
  - **TC-025868** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025868 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025868.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025868.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025868.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-025868.step3.purchase.json`
  - **TC-025869** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025869 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025869.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025869.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025869.step2.timeout-reversal.json`
  - **TC-025870** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025870 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025870.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025870.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025870.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025870.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025870.step4.timeout-reversal.json`
  - **TC-025871** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025871 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025871.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025871.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025871.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025871.step3.totals.json`
  - **TC-025872** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025872 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025872.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025872.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025872.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025872.step3.totals.json`
  - **TC-025873** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025873 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025873.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025873.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025873.step2.totals.json`
  - **TC-025876** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025876 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025876.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025877** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025877 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025877.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025879** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025879 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025879.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025918** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025918 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025918.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025920** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025920 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025920.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025921** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025921 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025921.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025922** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025922 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025922.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025923** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025923 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025923.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025925** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025925 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025925.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025926** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025926 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025926.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025931** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025931 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025931.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025932** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025932 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025932.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025933** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025933 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025933.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025934** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025934 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025934.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025937** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025937 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025937.json` — 6 segments, 51 elements (24 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025938** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025938 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025938.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025938.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025938.step2.reversal.json`
  - **TC-025939** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025939 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025939.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025939.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025939.step2.timeout-reversal.json`
  - **TC-025940** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025940 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025940.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025940.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-025940.step2.void.json`
  - **TC-025941** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025941 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025941.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025941.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025941.step2.timeout-reversal.json`
  - **TC-025942** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025942 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025942.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025942.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-025942.step2.split-tender.json`
  - **TC-025943** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025943 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025943.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025943.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025943.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-025943.step3.purchase.json`
  - **TC-025944** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025944 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025944.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025944.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025944.step2.timeout-reversal.json`
  - **TC-025945** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025945 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025945.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025945.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025945.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025945.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025945.step4.timeout-reversal.json`
  - **TC-025946** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025946 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025946.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025946.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025946.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025946.step3.totals.json`
  - **TC-025947** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025947 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025947.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025947.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025947.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025947.step3.totals.json`
  - **TC-025948** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025948 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025948.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025948.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025948.step2.totals.json`
  - **TC-025951** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025951 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025951.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025952** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025952 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025952.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025954** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025954 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025954.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025799** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025799 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025799.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025801** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025801 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025801.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025802** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025802 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025802.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025803** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025803 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025803.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025804** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025804 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025804.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025806** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025806 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025806.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025807** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025807 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025807.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025813** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025813 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025813.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025814** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025814 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025814.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025815** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025815 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025815.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025816** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025816 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025816.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025817** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025817 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025817.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025820** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025820 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025820.json` — 5 segments, 52 elements (24 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025821** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025821 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025821.json` — 5 segments, 49 elements (21 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025822** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025822 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025822.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025822.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025822.step2.reversal.json`
  - **TC-025823** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025823 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025823.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025823.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025823.step2.timeout-reversal.json`
  - **TC-025824** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025824 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025824.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025824.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-025824.step2.void.json`
  - **TC-025825** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025825 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025825.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025825.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025825.step2.timeout-reversal.json`
  - **TC-025826** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025826 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025826.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025826.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-025826.step2.split-tender.json`
  - **TC-025827** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025827 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025827.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025827.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025827.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-025827.step3.purchase.json`
  - **TC-025828** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025828 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025828.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025828.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025828.step2.timeout-reversal.json`
  - **TC-025829** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025829 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025829.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025829.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025829.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025829.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025829.step4.timeout-reversal.json`
  - **TC-025830** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025830 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025830.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025830.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025830.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025830.step3.totals.json`
  - **TC-025831** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025831 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025831.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025831.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025831.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025831.step3.totals.json`
  - **TC-025832** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025832 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025832.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025832.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025832.step2.totals.json`
  - **TC-025836** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025836 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025836.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025838** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025838 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025838.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025839** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025839 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025839.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025840** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025840 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025840.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025841** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025841 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025841.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025842** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025842 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025842.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025843** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe — TC-025843 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025843.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025880** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed — TC-025880 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025880.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025882** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed — TC-025882 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025882.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025883** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed — TC-025883 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025883.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025884** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed — TC-025884 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025884.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025885** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed — TC-025885 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025885.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025887** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed — TC-025887 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025887.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025888** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed — TC-025888 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025888.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025894** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed — TC-025894 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025894.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025895** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed — TC-025895 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025895.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025896** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed — TC-025896 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025896.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025897** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed — TC-025897 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025897.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025900** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed — TC-025900 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025900.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025901** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed — TC-025901 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025901.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025901.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025901.step2.reversal.json`
  - **TC-025902** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed — TC-025902 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025902.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025902.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025902.step2.timeout-reversal.json`
  - **TC-025903** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed — TC-025903 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025903.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025903.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-025903.step2.void.json`
  - **TC-025904** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed — TC-025904 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025904.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025904.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025904.step2.timeout-reversal.json`
  - **TC-025905** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed — TC-025905 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025905.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025905.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-025905.step2.split-tender.json`
  - **TC-025906** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed — TC-025906 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025906.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025906.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025906.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-025906.step3.purchase.json`
  - **TC-025907** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed — TC-025907 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025907.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025907.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025907.step2.timeout-reversal.json`
  - **TC-025908** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed — TC-025908 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025908.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025908.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025908.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025908.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025908.step4.timeout-reversal.json`
  - **TC-025909** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed — TC-025909 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025909.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025909.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025909.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025909.step3.totals.json`
  - **TC-025910** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed — TC-025910 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025910.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025910.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025910.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025910.step3.totals.json`
  - **TC-025911** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed — TC-025911 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025911.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025911.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025911.step2.totals.json`
  - **TC-025914** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed — TC-025914 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025914.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025915** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed — TC-025915 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025915.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025917** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed — TC-025917 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025917.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0071` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026007** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Magnetic Stripe — TC-026007 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026007.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026008** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Magnetic Stripe — TC-026008 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026008.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026008.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026008.step2.reversal.json`
  - **TC-026009** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Magnetic Stripe — TC-026009 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026009.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026009.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026009.step2.reversal.json`
  - **TC-026010** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Magnetic Stripe — TC-026010 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026010.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026010.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026010.step2.totals.json`
  - **TC-026011** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Magnetic Stripe — TC-026011 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026011.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026017** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-026017 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026017.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026018** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-026018 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026018.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026018.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026018.step2.reversal.json`
  - **TC-026019** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-026019 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026019.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026019.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026019.step2.reversal.json`
  - **TC-026020** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-026020 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026020.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026020.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026020.step2.totals.json`
  - **TC-026021** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-026021 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026021.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-MAGSTRIPE** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026001** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe — TC-026001 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026001.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7071` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-026002** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe — TC-026002 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026002.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026002.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026002.step2.reversal.json`
  - **TC-026003** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe — TC-026003 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026003.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026003.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026003.step2.reversal.json`
  - **TC-026004** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe — TC-026004 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026004.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026004.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026004.step2.totals.json`
  - **TC-026006** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe — TC-026006 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026006.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026006.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-026006.step2.void-return.json`
  - **TC-026023** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe — TC-026023 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026023.json` — 5 segments, 41 elements (19 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7071` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-026026** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe — TC-026026 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026026.json` — 5 segments, 41 elements (19 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7071` (spec_derived, pNone); `100.SegmentLength = 114` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-MANUAL** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-026012** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Manual / Keyed — TC-026012 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026012.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7071` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-026013** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Manual / Keyed — TC-026013 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026013.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026013.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026013.step2.reversal.json`
  - **TC-026014** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Manual / Keyed — TC-026014 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026014.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026014.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-026014.step2.reversal.json`
  - **TC-026015** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Manual / Keyed — TC-026015 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026015.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-026015.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-026015.step2.totals.json`
  - **TC-026016** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Manual / Keyed — TC-026016 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-026016.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7071` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEET_ONE-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Fleet One Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
