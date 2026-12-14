# Test cases - BR1 BUYPASS ATL105 American Express Credit

Build `full-atl105-ade66e249a`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 231 |
| Test cases | 587 |
| By status | pending_sme: 581, blocked_no_test_data: 6 |
| By polarity | Positive: 510, Negative: 77 |
| Verification | PASS: 587 |
| Verification level | PASS: 531, PASS_WITH_ADVISORIES: 56 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 245, ASSERT: 234, INFER: 108 |
| Scenarios with test cases | 48 / 231 |
| Validation | 44 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 109 |
| alternate_path Alternate path | 10 |
| decision_table Decision table | 85 |
| valid_flow Valid flow | 168 |
| fault_recovery Fault / recovery | 12 |
| idempotency_retry Idempotency / duplicate / retry | 8 |
| running_total Running total / state | 84 |
| response_check Response / oracle check | 73 |
| issuer_outcome Issuer outcome | 1 |
| invalid_transition Invalid state transition | 15 |
| pairwise Interaction (pairwise) | 8 |
| single_rule_broken Single rule broken | 14 |

## BR1 BUYPASS ATL105 American Express Credit


### BR1_TS1 BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS1_TC1 | TC-000663 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined | single_rule_broken | EMV Financial Transaction Request | 1 (FLAG) | pending_sme |
| BR1_TS1_TC2 | TC-000001 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS1_TC3 | TC-000002 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC4 | TC-000003 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC5 | TC-000004 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC6 | TC-000005 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC7 | TC-000006 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC8 | TC-000007 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC9 | TC-000008 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC10 | TC-000009 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC11 | TC-000010 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC12 | TC-000011 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contact Chip @ General Retail · attended POS #1] | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC13 | TC-000012 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contact Chip @ General Retail · attended POS 'Alternate Routing Fallback Indicator is optional with value' #2] | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC14 | TC-000013 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC15 | TC-000014 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC16 | TC-000015 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR1_TS1_TC17 | TC-000016 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cof = initial → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC18 | TC-000017 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC19 | TC-000018 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC20 | TC-000019 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS1_TC21 | TC-000020 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS1_TC22 | TC-000021 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides | decision_table | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR1_TS1_TC23 | TC-000022 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC24 | TC-000023 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with special payment = I → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS1_TC25 | TC-000024 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with special payment = R → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS1_TC26 | TC-000025 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC27 | TC-000026 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC28 | TC-000027 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC29 | TC-000028 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC30 | TC-000029 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC31 | TC-000030 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC32 | TC-000031 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC33 | TC-000032 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR1_TS1_TC34 | TC-000033 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS1_TC35 | TC-000034 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS1_TC36 | TC-000035 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS1_TC37 | TC-000036 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC38 | TC-000037 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR1_TS1_TC39 | TC-000038 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC40 | TC-000039 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 0 | 1: 4 (ASSERT) | pending_sme |
| BR1_TS1_TC41 | TC-000040 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC42 | TC-000041 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (no match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR1_TS2 BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS2_TC1 | TC-000661 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field Terminal Identifier sent empty → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR1_TS2_TC2 | TC-000042 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS2_TC3 | TC-000043 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC4 | TC-000044 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC5 | TC-000045 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC6 | TC-000046 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC7 | TC-000047 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC8 | TC-000048 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC9 | TC-000049 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC10 | TC-000050 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC11 | TC-000051 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC12 | TC-000052 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contactless Chip @ General Retail · attended POS #1] | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC13 | TC-000053 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contactless Chip @ General Retail · attended POS 'Alternate Routing Fallback Indicator is optional with value' #2] | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC14 | TC-000054 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC15 | TC-000055 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC16 | TC-000056 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR1_TS2_TC17 | TC-000057 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cof = initial → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC18 | TC-000058 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC19 | TC-000059 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC20 | TC-000060 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS2_TC21 | TC-000061 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS2_TC22 | TC-000062 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC23 | TC-000063 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with special payment = I → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS2_TC24 | TC-000064 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with special payment = R → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS2_TC25 | TC-000065 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC26 | TC-000066 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC27 | TC-000067 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC28 | TC-000068 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC29 | TC-000069 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC30 | TC-000070 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC31 | TC-000071 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC32 | TC-000072 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR1_TS2_TC33 | TC-000073 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS2_TC34 | TC-000074 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS2_TC35 | TC-000075 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS2_TC36 | TC-000076 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC37 | TC-000077 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR1_TS2_TC38 | TC-000078 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC39 | TC-000079 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 0 | 1: 4 (ASSERT) | pending_sme |
| BR1_TS2_TC40 | TC-000080 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC41 | TC-000081 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (no match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR1_TS3 BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS3_TC1 | TC-000082 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS3_TC2 | TC-000084 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC3 | TC-000085 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC4 | TC-000086 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC5 | TC-000087 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC6 | TC-000089 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC7 | TC-000090 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC8 | TC-000096 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS3_TC9 | TC-000097 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR1_TS3_TC10 | TC-000098 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cof = initial → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC11 | TC-000099 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC12 | TC-000100 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC13 | TC-000101 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS3_TC14 | TC-000102 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS3_TC15 | TC-000103 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with special payment = I → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS3_TC16 | TC-000104 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with special payment = R → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS3_TC17 | TC-000105 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC18 | TC-000106 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | pending_sme |
| BR1_TS3_TC19 | TC-000107 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC20 | TC-000108 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC21 | TC-000109 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC22 | TC-000110 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC23 | TC-000111 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC24 | TC-000112 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC25 | TC-000113 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC26 | TC-000114 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR1_TS3_TC27 | TC-000115 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS3_TC28 | TC-000116 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS3_TC29 | TC-000117 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS3_TC30 | TC-000119 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR1_TS3_TC31 | TC-000120 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC32 | TC-000124 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true, issuer returns A (Address only matches) → issuer_decides | issuer_outcome | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR1_TS3_TC33 | TC-000131 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR1_TS4 BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS4_TC1 | TC-000132 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS4_TC2 | TC-000134 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS4_TC3 | TC-000135 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS4_TC4 | TC-000136 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS4_TC5 | TC-000137 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS4_TC6 | TC-000139 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS4_TC7 | TC-000140 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS4_TC8 | TC-000146 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR1_TS4_TC9 | TC-000147 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cof = initial → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS4_TC10 | TC-000148 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS4_TC11 | TC-000149 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS4_TC12 | TC-000150 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS4_TC13 | TC-000151 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS4_TC14 | TC-000152 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with special payment = I → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS4_TC15 | TC-000153 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with special payment = R → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS4_TC16 | TC-000154 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS4_TC17 | TC-000155 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS4_TC18 | TC-000156 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS4_TC19 | TC-000157 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS4_TC20 | TC-000158 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS4_TC21 | TC-000159 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS4_TC22 | TC-000160 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS4_TC23 | TC-000161 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR1_TS4_TC24 | TC-000162 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS4_TC25 | TC-000163 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS4_TC26 | TC-000164 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS4_TC27 | TC-000166 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR1_TS4_TC28 | TC-000167 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR1_TS5 BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS5_TC1 | TC-000171 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS5_TC2 | TC-000173 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS5_TC3 | TC-000174 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS5_TC4 | TC-000175 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS5_TC5 | TC-000176 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS5_TC6 | TC-000178 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS5_TC7 | TC-000179 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS5_TC8 | TC-000185 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR1_TS5_TC9 | TC-000186 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cof = initial → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS5_TC10 | TC-000187 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS5_TC11 | TC-000188 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS5_TC12 | TC-000189 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS5_TC13 | TC-000190 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS5_TC14 | TC-000191 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with special payment = I → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS5_TC15 | TC-000192 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with special payment = R → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS5_TC16 | TC-000193 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS5_TC17 | TC-000194 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS5_TC18 | TC-000195 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS5_TC19 | TC-000196 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS5_TC20 | TC-000197 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS5_TC21 | TC-000198 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS5_TC22 | TC-000199 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS5_TC23 | TC-000200 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR1_TS5_TC24 | TC-000201 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS5_TC25 | TC-000202 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS5_TC26 | TC-000203 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS5_TC27 | TC-000205 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR1_TS5_TC28 | TC-000206 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR1_TS6 BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS6_TC1 | TC-000210 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS6_TC2 | TC-000212 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS6_TC3 | TC-000213 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS6_TC4 | TC-000214 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS6_TC5 | TC-000215 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS6_TC6 | TC-000217 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS6_TC7 | TC-000218 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS6_TC8 | TC-000224 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR1_TS6_TC9 | TC-000225 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with cof = initial → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS6_TC10 | TC-000226 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS6_TC11 | TC-000227 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS6_TC12 | TC-000228 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS6_TC13 | TC-000229 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS6_TC14 | TC-000230 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with special payment = I → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS6_TC15 | TC-000231 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with special payment = R → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS6_TC16 | TC-000232 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS6_TC17 | TC-000233 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS6_TC18 | TC-000234 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS6_TC19 | TC-000235 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS6_TC20 | TC-000236 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS6_TC21 | TC-000237 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS6_TC22 | TC-000238 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS6_TC23 | TC-000239 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR1_TS6_TC24 | TC-000240 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS6_TC25 | TC-000241 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS6_TC26 | TC-000242 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS6_TC27 | TC-000244 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR1_TS6_TC28 | TC-000245 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR1_TS7 BUYPASS ATL105 American Express Credit Purchase/Capture – Credential on File (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS7_TC1 | TC-000249 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS7_TC2 | TC-000251 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS7_TC3 | TC-000252 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS7_TC4 | TC-000253 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS7_TC5 | TC-000254 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS7_TC6 | TC-000256 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS7_TC7 | TC-000257 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS7_TC8 | TC-000263 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR1_TS7_TC9 | TC-000264 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS7_TC10 | TC-000265 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS7_TC11 | TC-000266 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS7_TC12 | TC-000267 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS7_TC13 | TC-000268 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture with special payment = I → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS7_TC14 | TC-000269 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture with special payment = R → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS7_TC15 | TC-000270 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS7_TC16 | TC-000271 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS7_TC17 | TC-000272 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS7_TC18 | TC-000273 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS7_TC19 | TC-000274 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS7_TC20 | TC-000275 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS7_TC21 | TC-000276 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS7_TC22 | TC-000277 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR1_TS7_TC23 | TC-000278 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS7_TC24 | TC-000279 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS7_TC25 | TC-000280 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS7_TC26 | TC-000282 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR1_TS7_TC27 | TC-000283 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR1_TS8 BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS8_TC1 | TC-000287 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC2 | TC-000289 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC3 | TC-000290 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC4 | TC-000291 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC5 | TC-000292 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC6 | TC-000294 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC7 | TC-000295 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC8 | TC-000301 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC9 | TC-000302 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cof = initial → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC10 | TC-000303 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC11 | TC-000304 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC12 | TC-000305 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvv2 = mismatch → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC13 | TC-000306 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvv2 = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC14 | TC-000307 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR1_TS8_TC15 | TC-000308 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with special payment = I → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC16 | TC-000309 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with special payment = R → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC17 | TC-000310 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC18 | TC-000311 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC19 | TC-000312 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC20 | TC-000313 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC21 | TC-000314 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC22 | TC-000315 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC23 | TC-000316 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC24 | TC-000317 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC25 | TC-000318 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC26 | TC-000319 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC27 | TC-000320 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC28 | TC-000322 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS8_TC29 | TC-000323 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR1_TS9 BUYPASS ATL105 American Express Credit Mail/Phone Purchase – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS9_TC1 | TC-000327 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase → approved (to confirm) | happy_path | 6 | 1: 0 (FLAG) | pending_sme |
| BR1_TS9_TC2 | TC-000328 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal → approved | valid_flow | 6 -> C | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS9_TC3 | TC-000329 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Time-out Reversal → approved | valid_flow | 6 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS9_TC4 | TC-000330 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal → approved | fault_recovery | 6 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS9_TC5 | TC-000331 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal, then Mail/Phone Purchase (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 6 -> Z -> 6 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR1_TS9_TC6 | TC-000332 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> C -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS9_TC7 | TC-000333 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS9_TC8 | TC-000334 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS9_TC9 | TC-000335 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (card issuer declines) → declined (to confirm) | response_check | 6 | 1: 1 (FLAG) | pending_sme |
| BR1_TS9_TC10 | TC-000336 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) | response_check | 6 | 1: 4 (FLAG) | pending_sme |

### BR1_TS10 BUYPASS ATL105 American Express Credit Mail/Phone Purchase – Credential on File (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS10_TC1 | TC-000337 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase → approved (to confirm) | happy_path | 6 | 1: 0 (FLAG) | pending_sme |
| BR1_TS10_TC2 | TC-000338 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal → approved | valid_flow | 6 -> C | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS10_TC3 | TC-000339 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Time-out Reversal → approved | valid_flow | 6 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS10_TC4 | TC-000340 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal → approved | fault_recovery | 6 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS10_TC5 | TC-000341 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal, then Mail/Phone Purchase (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 6 -> Z -> 6 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR1_TS10_TC6 | TC-000342 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> C -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS10_TC7 | TC-000343 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS10_TC8 | TC-000344 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS10_TC9 | TC-000345 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (card issuer declines) → declined (to confirm) | response_check | 6 | 1: 1 (FLAG) | pending_sme |
| BR1_TS10_TC10 | TC-000346 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) | response_check | 6 | 1: 4 (FLAG) | pending_sme |

### BR1_TS11 BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS11_TC1 | TC-000347 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR1_TS11_TC2 | TC-000348 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR1_TS11_TC3 | TC-000349 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS11_TC4 | TC-000350 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS11_TC5 | TC-000351 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR1_TS11_TC6 | TC-000352 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR1_TS11_TC7 | TC-000353 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS11_TC8 | TC-000354 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS11_TC9 | TC-000355 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS11_TC10 | TC-000356 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR1_TS11_TC11 | TC-000357 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS11_TC12 | TC-000358 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS11_TC13 | TC-000359 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR1_TS11_TC14 | TC-000360 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS11_TC15 | TC-000361 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS11_TC16 | TC-000362 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS11_TC17 | TC-000363 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved | pairwise | 3 | 1: 2 (ASSERT) | pending_sme |
| BR1_TS11_TC18 | TC-000364 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR1_TS11_TC19 | TC-000365 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR1_TS12 BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS12_TC1 | TC-000658 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only Required field Account Number omitted → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR1_TS12_TC2 | TC-000664 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only Approval Number contains a character outside its character type (AN) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR1_TS12_TC3 | TC-000366 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR1_TS12_TC4 | TC-000367 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR1_TS12_TC5 | TC-000368 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS12_TC6 | TC-000369 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS12_TC7 | TC-000370 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR1_TS12_TC8 | TC-000371 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR1_TS12_TC9 | TC-000372 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS12_TC10 | TC-000373 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS12_TC11 | TC-000374 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS12_TC12 | TC-000375 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR1_TS12_TC13 | TC-000376 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS12_TC14 | TC-000377 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS12_TC15 | TC-000378 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR1_TS12_TC16 | TC-000379 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS12_TC17 | TC-000380 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS12_TC18 | TC-000381 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS12_TC19 | TC-000382 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved | pairwise | 3 | 1: 2 (ASSERT) | pending_sme |
| BR1_TS12_TC20 | TC-000383 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR1_TS12_TC21 | TC-000384 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR1_TS13 BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS13_TC1 | TC-000385 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR1_TS13_TC2 | TC-000386 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR1_TS13_TC3 | TC-000387 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS13_TC4 | TC-000388 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS13_TC5 | TC-000389 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR1_TS13_TC6 | TC-000390 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR1_TS13_TC7 | TC-000391 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS13_TC8 | TC-000392 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS13_TC9 | TC-000393 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS13_TC10 | TC-000394 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR1_TS13_TC11 | TC-000395 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR1_TS13_TC12 | TC-000396 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS13_TC13 | TC-000397 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS13_TC14 | TC-000398 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS13_TC15 | TC-000399 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR1_TS13_TC16 | TC-000400 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR1_TS14 BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS14_TC1 | TC-000401 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR1_TS14_TC2 | TC-000402 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR1_TS14_TC3 | TC-000403 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS14_TC4 | TC-000404 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS14_TC5 | TC-000405 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR1_TS14_TC6 | TC-000406 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR1_TS14_TC7 | TC-000407 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS14_TC8 | TC-000408 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS14_TC9 | TC-000409 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS14_TC10 | TC-000410 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR1_TS14_TC11 | TC-000411 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR1_TS14_TC12 | TC-000412 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS14_TC13 | TC-000413 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS14_TC14 | TC-000414 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS14_TC15 | TC-000415 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR1_TS14_TC16 | TC-000416 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR1_TS15 BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS15_TC1 | TC-000417 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR1_TS15_TC2 | TC-000418 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR1_TS15_TC3 | TC-000419 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS15_TC4 | TC-000420 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS15_TC5 | TC-000421 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR1_TS15_TC6 | TC-000422 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR1_TS15_TC7 | TC-000423 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS15_TC8 | TC-000424 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS15_TC9 | TC-000425 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS15_TC10 | TC-000426 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR1_TS15_TC11 | TC-000427 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR1_TS15_TC12 | TC-000428 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS15_TC13 | TC-000429 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS15_TC14 | TC-000430 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS15_TC15 | TC-000431 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR1_TS15_TC16 | TC-000432 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR1_TS16 BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS16_TC1 | TC-000433 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR1_TS16_TC2 | TC-000434 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR1_TS16_TC3 | TC-000435 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS16_TC4 | TC-000436 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS16_TC5 | TC-000437 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR1_TS16_TC6 | TC-000438 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR1_TS16_TC7 | TC-000439 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS16_TC8 | TC-000440 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS16_TC9 | TC-000441 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS16_TC10 | TC-000442 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR1_TS16_TC11 | TC-000443 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR1_TS16_TC12 | TC-000444 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS16_TC13 | TC-000445 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS16_TC14 | TC-000446 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS16_TC15 | TC-000447 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR1_TS16_TC16 | TC-000448 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR1_TS17 BUYPASS ATL105 American Express Credit Authorization Only – Credential on File (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS17_TC1 | TC-000449 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR1_TS17_TC2 | TC-000450 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR1_TS17_TC3 | TC-000451 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS17_TC4 | TC-000452 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS17_TC5 | TC-000453 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR1_TS17_TC6 | TC-000454 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR1_TS17_TC7 | TC-000455 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS17_TC8 | TC-000456 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS17_TC9 | TC-000457 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS17_TC10 | TC-000458 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR1_TS17_TC11 | TC-000459 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR1_TS17_TC12 | TC-000460 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS17_TC13 | TC-000461 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS17_TC14 | TC-000462 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS17_TC15 | TC-000463 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR1_TS17_TC16 | TC-000464 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR1_TS18 BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS18_TC1 | TC-000465 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS18_TC2 | TC-000466 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS18_TC3 | TC-000467 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS18_TC4 | TC-000468 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS18_TC5 | TC-000469 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS18_TC6 | TC-000470 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS18_TC7 | TC-000471 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS18_TC8 | TC-000472 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS18_TC9 | TC-000473 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS18_TC10 | TC-000474 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 3 -> 3 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS18_TC11 | TC-000475 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS18_TC12 | TC-000476 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS18_TC13 | TC-000477 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS18_TC14 | TC-000478 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS18_TC15 | TC-000479 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS18_TC16 | TC-000480 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR1_TS19 BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS19_TC1 | TC-000481 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only → approved (to confirm) | happy_path | B | 1: 2 (FLAG) | pending_sme |
| BR1_TS19_TC2 | TC-000482 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only with Currency Code Information → approved | happy_path | B | 1: 2 (ASSERT) | pending_sme |
| BR1_TS19_TC3 | TC-000483 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Cancellation → approved | valid_flow | B -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS19_TC4 | TC-000484 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase → approved | valid_flow | B -> 6 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS19_TC5 | TC-000485 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | B -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR1_TS19_TC6 | TC-000486 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | B -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS19_TC7 | TC-000487 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase, then Totals Request (totals before/after the flow) → approved | running_total | B -> 6 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS19_TC8 | TC-000488 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | B -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS19_TC9 | TC-000489 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase (card issuer declines) → declined | response_check | B -> 6 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR1_TS19_TC10 | TC-000490 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only (card issuer declines) → declined (to confirm) | response_check | B | 1: 1 (FLAG) | pending_sme |
| BR1_TS19_TC11 | TC-000491 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) | response_check | B | 1: 3 (FLAG) | pending_sme |
| BR1_TS19_TC12 | TC-000492 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |
| BR1_TS19_TC13 | TC-000493 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |
| BR1_TS19_TC14 | TC-000494 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 02 (Magnetic Stripe, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |
| BR1_TS19_TC15 | TC-000495 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 91 (Contactless Magnetic Stripe, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |
| BR1_TS19_TC16 | TC-000496 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 79 (Chip Fallback, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |
| BR1_TS19_TC17 | TC-000497 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 82 (Contactless Mobile Commerce Device, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |

### BR1_TS20 BUYPASS ATL105 American Express Credit Mail/Phone Authorization Only – Credential on File (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS20_TC1 | TC-000498 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only → approved (to confirm) | happy_path | B | 1: 2 (FLAG) | pending_sme |
| BR1_TS20_TC2 | TC-000499 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only with Currency Code Information → approved | happy_path | B | 1: 2 (ASSERT) | pending_sme |
| BR1_TS20_TC3 | TC-000500 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Cancellation → approved | valid_flow | B -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS20_TC4 | TC-000501 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase → approved | valid_flow | B -> 6 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS20_TC5 | TC-000502 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | B -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR1_TS20_TC6 | TC-000503 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | B -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS20_TC7 | TC-000504 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase, then Totals Request (totals before/after the flow) → approved | running_total | B -> 6 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS20_TC8 | TC-000505 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | B -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS20_TC9 | TC-000506 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase (card issuer declines) → declined | response_check | B -> 6 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR1_TS20_TC10 | TC-000507 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only (card issuer declines) → declined (to confirm) | response_check | B | 1: 1 (FLAG) | pending_sme |
| BR1_TS20_TC11 | TC-000508 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) | response_check | B | 1: 3 (FLAG) | pending_sme |

### BR1_TS21 BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS21_TC1 | TC-000665 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return Local Date and Local Time one byte over its documented maximum length (10) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR1_TS21_TC2 | TC-000509 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR1_TS21_TC3 | TC-000510 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS21_TC4 | TC-000511 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS21_TC5 | TC-000512 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS21_TC6 | TC-000513 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm) | pairwise | 7 | 1: 0 (FLAG) | pending_sme |
| BR1_TS21_TC7 | TC-000514 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR1_TS22 BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS22_TC1 | TC-000659 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Account Number one byte over its documented maximum length (24) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR1_TS22_TC2 | TC-000515 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR1_TS22_TC3 | TC-000516 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS22_TC4 | TC-000517 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS22_TC5 | TC-000518 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS22_TC6 | TC-000519 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm) | pairwise | 7 | 1: 0 (FLAG) | pending_sme |
| BR1_TS22_TC7 | TC-000520 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR1_TS23 BUYPASS ATL105 American Express Credit Merchandise Return – Magnetic Stripe (spec_implied)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS23_TC1 | TC-000521 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR1_TS23_TC2 | TC-000522 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS23_TC3 | TC-000523 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS23_TC4 | TC-000524 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS23_TC5 | TC-000525 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR1_TS24 BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS24_TC1 | TC-000526 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR1_TS24_TC2 | TC-000527 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS24_TC3 | TC-000528 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS24_TC4 | TC-000529 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS24_TC5 | TC-000530 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR1_TS25 BUYPASS ATL105 American Express Credit Merchandise Return – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS25_TC1 | TC-000660 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Merchandise Return Required field Prompt Code omitted → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR1_TS25_TC2 | TC-000531 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR1_TS25_TC3 | TC-000532 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS25_TC4 | TC-000533 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS25_TC5 | TC-000534 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS25_TC6 | TC-000535 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR1_TS26 BUYPASS ATL105 American Express Credit Merchandise Return – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS26_TC1 | TC-000536 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR1_TS26_TC2 | TC-000537 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS26_TC3 | TC-000538 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS26_TC4 | TC-000539 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS26_TC5 | TC-000540 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR1_TS27 BUYPASS ATL105 American Express Credit Merchandise Return – Credential on File (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS27_TC1 | TC-000541 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR1_TS27_TC2 | TC-000542 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS27_TC3 | TC-000543 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS27_TC4 | TC-000544 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS27_TC5 | TC-000545 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR1_TS28 BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS28_TC1 | TC-000546 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS28_TC2 | TC-000547 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS28_TC3 | TC-000548 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS28_TC4 | TC-000549 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS28_TC5 | TC-000550 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR1_TS29 BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS29_TC1 | TC-000551 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR1_TS29_TC2 | TC-000552 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS29_TC3 | TC-000553 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry on a POS terminal with offline pin → approved | pairwise | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR1_TS29_TC4 | TC-000554 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR1_TS30 BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS30_TC1 | TC-000662 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Terminal Identifier one byte over its documented maximum length (22) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR1_TS30_TC2 | TC-000555 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR1_TS30_TC3 | TC-000556 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS30_TC4 | TC-000557 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry on a POS terminal with offline pin → approved | pairwise | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR1_TS30_TC5 | TC-000558 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR1_TS31 BUYPASS ATL105 American Express Credit Balance Inquiry – Magnetic Stripe (spec_implied)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS31_TC1 | TC-000559 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR1_TS31_TC2 | TC-000560 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS31_TC3 | TC-000561 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR1_TS32 BUYPASS ATL105 American Express Credit Balance Inquiry – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS32_TC1 | TC-000562 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR1_TS32_TC2 | TC-000563 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS32_TC3 | TC-000564 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR1_TS33 BUYPASS ATL105 American Express Credit Balance Inquiry – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS33_TC1 | TC-000565 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR1_TS33_TC2 | TC-000566 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS33_TC3 | TC-000567 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR1_TS34 BUYPASS ATL105 American Express Credit Balance Inquiry – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS34_TC1 | TC-000568 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR1_TS34_TC2 | TC-000569 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS34_TC3 | TC-000570 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Chip Fallback Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR1_TS35 BUYPASS ATL105 American Express Credit Balance Inquiry – Credential on File (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS35_TC1 | TC-000571 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR1_TS35_TC2 | TC-000572 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS35_TC3 | TC-000573 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR1_TS36 BUYPASS ATL105 American Express Credit Balance Inquiry – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS36_TC1 | TC-000574 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS36_TC2 | TC-000575 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS36_TC3 | TC-000576 | BUYPASS ATL105 American Express Credit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR1_TS161 BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS161_TC1 | TC-000577 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture → approved (to confirm) | happy_path | 4 | 1: 0 (FLAG) | pending_sme |
| BR1_TS161_TC2 | TC-000578 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture with Product Code Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS161_TC3 | TC-000579 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture with Purchase Card Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR1_TS161_TC4 | TC-000580 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS161_TC5 | TC-000581 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture (Additional Information Data Segment returned) → approved | response_check | 4 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS161_TC6 | TC-000582 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 4 | 1: 4 (ASSERT) | pending_sme |

### BR1_TS162 BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS162_TC1 | TC-000583 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture → approved (to confirm) | happy_path | 4 | 1: 0 (FLAG) | pending_sme |
| BR1_TS162_TC2 | TC-000584 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture with Product Code Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS162_TC3 | TC-000585 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture with Purchase Card Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR1_TS162_TC4 | TC-000586 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS162_TC5 | TC-000587 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture (Additional Information Data Segment returned) → approved | response_check | 4 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS162_TC6 | TC-000588 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 4 | 1: 4 (ASSERT) | pending_sme |

### BR1_TS163 BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS163_TC1 | TC-000589 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 4 | 1: 0 (FLAG) | pending_sme |
| BR1_TS163_TC2 | TC-000591 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture with Purchase Card Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR1_TS163_TC3 | TC-000592 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS163_TC4 | TC-000594 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 4 | 1: 4 (ASSERT) | pending_sme |

### BR1_TS164 BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS164_TC1 | TC-000595 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 4 | 1: 0 (FLAG) | pending_sme |
| BR1_TS164_TC2 | TC-000597 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture with Purchase Card Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR1_TS164_TC3 | TC-000598 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS164_TC4 | TC-000600 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 4 | 1: 4 (ASSERT) | pending_sme |

### BR1_TS165 BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS165_TC1 | TC-000601 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 4 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS165_TC2 | TC-000603 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture with Purchase Card Data Segment sent → approved (support to confirm) | decision_table | 4 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR1_TS165_TC3 | TC-000604 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 4 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS165_TC4 | TC-000606 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (support to confirm) | response_check | 4 | 1: not stated by the spec (FLAG) | pending_sme |

### BR1_TS166 BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS166_TC1 | TC-000607 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only → approved (to confirm) | happy_path | 5 | 1: 2 (FLAG) | pending_sme |
| BR1_TS166_TC2 | TC-000608 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Cancellation → approved | valid_flow | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS166_TC3 | TC-000609 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS166_TC4 | TC-000610 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 5 -> 4 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR1_TS166_TC5 | TC-000611 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #1] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS166_TC6 | TC-000612 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #1] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS166_TC7 | TC-000613 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 5 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS166_TC8 | TC-000614 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 5 -> 5 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR1_TS166_TC9 | TC-000615 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #2] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS166_TC10 | TC-000616 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #2] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS166_TC11 | TC-000617 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 5 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |

### BR1_TS167 BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS167_TC1 | TC-000618 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only → approved (to confirm) | happy_path | 5 | 1: 2 (FLAG) | pending_sme |
| BR1_TS167_TC2 | TC-000619 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Cancellation → approved | valid_flow | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS167_TC3 | TC-000620 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS167_TC4 | TC-000621 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 5 -> 4 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR1_TS167_TC5 | TC-000622 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #1] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS167_TC6 | TC-000623 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #1] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS167_TC7 | TC-000624 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 5 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS167_TC8 | TC-000625 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 5 -> 5 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR1_TS167_TC9 | TC-000626 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #2] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS167_TC10 | TC-000627 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #2] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS167_TC11 | TC-000628 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 5 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |

### BR1_TS168 BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS168_TC1 | TC-000629 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 5 | 1: 2 (FLAG) | pending_sme |
| BR1_TS168_TC2 | TC-000630 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS168_TC3 | TC-000631 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS168_TC4 | TC-000632 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 5 -> 4 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR1_TS168_TC5 | TC-000633 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS168_TC6 | TC-000634 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS168_TC7 | TC-000635 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 5 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS168_TC8 | TC-000636 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 5 -> 5 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR1_TS168_TC9 | TC-000637 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 5 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |

### BR1_TS169 BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS169_TC1 | TC-000638 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 5 | 1: 2 (FLAG) | pending_sme |
| BR1_TS169_TC2 | TC-000639 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS169_TC3 | TC-000640 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS169_TC4 | TC-000641 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 5 -> 4 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR1_TS169_TC5 | TC-000642 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS169_TC6 | TC-000643 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS169_TC7 | TC-000644 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 5 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS169_TC8 | TC-000645 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 5 -> 5 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR1_TS169_TC9 | TC-000646 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 5 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |

### BR1_TS170 BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS170_TC1 | TC-000647 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm) | happy_path | 5 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS170_TC2 | TC-000648 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 5 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS170_TC3 | TC-000649 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 5 -> 4 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS170_TC4 | TC-000650 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 5 -> 4 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS170_TC5 | TC-000651 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 5 -> 4 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS170_TC6 | TC-000652 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 5 -> 4 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS170_TC7 | TC-000653 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm) | valid_flow | 5 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS170_TC8 | TC-000654 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 5 -> 5 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS170_TC9 | TC-000655 | BUYPASS ATL105 American Express Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 5 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |

### BR1_TS171 BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS171_TC1 | TC-000656 | BUYPASS ATL105 American Express Credit SAMPLE MCC 5542 CAT EMV Contact Chip Purchase/Capture on a CAT terminal with offline pin → approved | pairwise | 4 | 1: 0 (ASSERT) | pending_sme |

### BR1_TS172 BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS172_TC1 | TC-000657 | BUYPASS ATL105 American Express Credit SAMPLE MCC 5542 CAT EMV Contactless Chip Purchase/Capture on a CAT terminal with offline pin → approved | pairwise | 4 | 1: 0 (ASSERT) | pending_sme |

## Scenarios without test cases

- BR1_TS37 BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip
- BR1_TS38 BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip
- BR1_TS39 BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe
- BR1_TS40 BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe
- BR1_TS41 BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR1_TS42 BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip
- BR1_TS43 BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip
- BR1_TS44 BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe
- BR1_TS45 BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe
- BR1_TS46 BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device
- BR1_TS47 BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip
- BR1_TS48 BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip
- BR1_TS49 BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe
- BR1_TS50 BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe
- BR1_TS51 BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed
- BR1_TS52 BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback
- BR1_TS53 BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR1_TS54 BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip
- BR1_TS55 BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip
- BR1_TS56 BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe
- BR1_TS57 BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe
- BR1_TS58 BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed
- BR1_TS59 BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback
- BR1_TS60 BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device
- BR1_TS61 BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip
- BR1_TS62 BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip
- BR1_TS63 BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe
- BR1_TS64 BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe
- BR1_TS65 BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR1_TS66 BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip
- BR1_TS67 BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip
- BR1_TS68 BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe
- BR1_TS69 BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe
- BR1_TS70 BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device
- BR1_TS71 BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip
- BR1_TS72 BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip
- BR1_TS73 BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe
- BR1_TS74 BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe
- BR1_TS75 BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed
- BR1_TS76 BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback
- BR1_TS77 BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR1_TS78 BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contact Chip
- BR1_TS79 BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contactless Chip
- BR1_TS80 BUYPASS ATL105 American Express Credit Merchandise Return – Magnetic Stripe
- BR1_TS81 BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Magnetic Stripe
- BR1_TS82 BUYPASS ATL105 American Express Credit Merchandise Return – Manual / Keyed
- BR1_TS83 BUYPASS ATL105 American Express Credit Merchandise Return – Chip Fallback
- BR1_TS84 BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Mobile Commerce Device
- BR1_TS85 BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contact Chip
- BR1_TS86 BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contactless Chip
- BR1_TS87 BUYPASS ATL105 American Express Credit Balance Inquiry – Magnetic Stripe
- BR1_TS88 BUYPASS ATL105 American Express Credit Balance Inquiry – Contactless Magnetic Stripe
- BR1_TS89 BUYPASS ATL105 American Express Credit Balance Inquiry – Manual / Keyed
- BR1_TS90 BUYPASS ATL105 American Express Credit Balance Inquiry – Chip Fallback
- BR1_TS91 BUYPASS ATL105 American Express Credit Balance Inquiry – Contactless Mobile Commerce Device
- BR1_TS92 BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip
- BR1_TS93 BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip
- BR1_TS94 BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe
- BR1_TS95 BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe
- BR1_TS96 BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR1_TS97 BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip
- BR1_TS98 BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip
- BR1_TS99 BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe
- BR1_TS100 BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe
- BR1_TS101 BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device
- BR1_TS102 BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip
- BR1_TS103 BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip
- BR1_TS104 BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe
- BR1_TS105 BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe
- BR1_TS106 BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed
- BR1_TS107 BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback
- BR1_TS108 BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR1_TS109 BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip
- BR1_TS110 BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip
- BR1_TS111 BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe
- BR1_TS112 BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe
- BR1_TS113 BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed
- BR1_TS114 BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback
- BR1_TS115 BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device
- BR1_TS116 BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contact Chip
- BR1_TS117 BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contactless Chip
- BR1_TS118 BUYPASS ATL105 American Express Credit Merchandise Return – Magnetic Stripe
- BR1_TS119 BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Magnetic Stripe
- BR1_TS120 BUYPASS ATL105 American Express Credit Merchandise Return – Manual / Keyed
- BR1_TS121 BUYPASS ATL105 American Express Credit Merchandise Return – Chip Fallback
- BR1_TS122 BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Mobile Commerce Device
- BR1_TS123 BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contact Chip
- BR1_TS124 BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contactless Chip
- BR1_TS125 BUYPASS ATL105 American Express Credit Balance Inquiry – Magnetic Stripe
- BR1_TS126 BUYPASS ATL105 American Express Credit Balance Inquiry – Contactless Magnetic Stripe
- BR1_TS127 BUYPASS ATL105 American Express Credit Balance Inquiry – Manual / Keyed
- BR1_TS128 BUYPASS ATL105 American Express Credit Balance Inquiry – Chip Fallback
- BR1_TS129 BUYPASS ATL105 American Express Credit Balance Inquiry – Contactless Mobile Commerce Device
- BR1_TS130 BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip
- BR1_TS131 BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip
- BR1_TS132 BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe
- BR1_TS133 BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe
- BR1_TS134 BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR1_TS135 BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip
- BR1_TS136 BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip
- BR1_TS137 BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe
- BR1_TS138 BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe
- BR1_TS139 BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device
- BR1_TS140 BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip
- BR1_TS141 BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip
- BR1_TS142 BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe
- BR1_TS143 BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe
- BR1_TS144 BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed
- BR1_TS145 BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback
- BR1_TS146 BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR1_TS147 BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip
- BR1_TS148 BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip
- BR1_TS149 BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe
- BR1_TS150 BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe
- BR1_TS151 BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed
- BR1_TS152 BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback
- BR1_TS153 BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device
- BR1_TS154 BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contact Chip
- BR1_TS155 BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contactless Chip
- BR1_TS156 BUYPASS ATL105 American Express Credit Merchandise Return – Magnetic Stripe
- BR1_TS157 BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Magnetic Stripe
- BR1_TS158 BUYPASS ATL105 American Express Credit Merchandise Return – Manual / Keyed
- BR1_TS159 BUYPASS ATL105 American Express Credit Merchandise Return – Chip Fallback
- BR1_TS160 BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Mobile Commerce Device
- BR1_TS173 BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe
- BR1_TS174 BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe
- BR1_TS175 BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR1_TS176 BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip
- BR1_TS177 BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip
- BR1_TS178 BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe
- BR1_TS179 BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe
- BR1_TS180 BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed
- BR1_TS181 BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback
- BR1_TS182 BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR1_TS183 BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip
- BR1_TS184 BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip
- BR1_TS185 BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe
- BR1_TS186 BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe
- BR1_TS187 BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed
- BR1_TS188 BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback
- BR1_TS189 BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device
- BR1_TS190 BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contact Chip
- BR1_TS191 BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contactless Chip
- BR1_TS192 BUYPASS ATL105 American Express Credit Merchandise Return – Magnetic Stripe
- BR1_TS193 BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Magnetic Stripe
- BR1_TS194 BUYPASS ATL105 American Express Credit Merchandise Return – Manual / Keyed
- BR1_TS195 BUYPASS ATL105 American Express Credit Merchandise Return – Chip Fallback
- BR1_TS196 BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Mobile Commerce Device
- BR1_TS197 BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contact Chip
- BR1_TS198 BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contactless Chip
- BR1_TS199 BUYPASS ATL105 American Express Credit Balance Inquiry – Magnetic Stripe
- BR1_TS200 BUYPASS ATL105 American Express Credit Balance Inquiry – Contactless Magnetic Stripe
- BR1_TS201 BUYPASS ATL105 American Express Credit Balance Inquiry – Manual / Keyed
- BR1_TS202 BUYPASS ATL105 American Express Credit Balance Inquiry – Chip Fallback
- BR1_TS203 BUYPASS ATL105 American Express Credit Balance Inquiry – Contactless Mobile Commerce Device
- BR1_TS204 BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip
- BR1_TS205 BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip
- BR1_TS206 BUYPASS ATL105 American Express Credit Purchase/Capture – Magnetic Stripe
- BR1_TS207 BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Magnetic Stripe
- BR1_TS208 BUYPASS ATL105 American Express Credit Purchase/Capture – Manual / Keyed
- BR1_TS209 BUYPASS ATL105 American Express Credit Purchase/Capture – Chip Fallback
- BR1_TS210 BUYPASS ATL105 American Express Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR1_TS211 BUYPASS ATL105 American Express Credit Authorization Only – EMV Contact Chip
- BR1_TS212 BUYPASS ATL105 American Express Credit Authorization Only – EMV Contactless Chip
- BR1_TS213 BUYPASS ATL105 American Express Credit Authorization Only – Magnetic Stripe
- BR1_TS214 BUYPASS ATL105 American Express Credit Authorization Only – Contactless Magnetic Stripe
- BR1_TS215 BUYPASS ATL105 American Express Credit Authorization Only – Manual / Keyed
- BR1_TS216 BUYPASS ATL105 American Express Credit Authorization Only – Chip Fallback
- BR1_TS217 BUYPASS ATL105 American Express Credit Authorization Only – Contactless Mobile Commerce Device
- BR1_TS218 BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contact Chip
- BR1_TS219 BUYPASS ATL105 American Express Credit Merchandise Return – EMV Contactless Chip
- BR1_TS220 BUYPASS ATL105 American Express Credit Merchandise Return – Magnetic Stripe
- BR1_TS221 BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Magnetic Stripe
- BR1_TS222 BUYPASS ATL105 American Express Credit Merchandise Return – Manual / Keyed
- BR1_TS223 BUYPASS ATL105 American Express Credit Merchandise Return – Chip Fallback
- BR1_TS224 BUYPASS ATL105 American Express Credit Merchandise Return – Contactless Mobile Commerce Device
- BR1_TS225 BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contact Chip
- BR1_TS226 BUYPASS ATL105 American Express Credit Balance Inquiry – EMV Contactless Chip
- BR1_TS227 BUYPASS ATL105 American Express Credit Balance Inquiry – Magnetic Stripe
- BR1_TS228 BUYPASS ATL105 American Express Credit Balance Inquiry – Contactless Magnetic Stripe
- BR1_TS229 BUYPASS ATL105 American Express Credit Balance Inquiry – Manual / Keyed
- BR1_TS230 BUYPASS ATL105 American Express Credit Balance Inquiry – Chip Fallback
- BR1_TS231 BUYPASS ATL105 American Express Credit Balance Inquiry – Contactless Mobile Commerce Device

## Planned but not generated

- BR1_TS1 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS1 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 90 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS2 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS2 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 91 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS3 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS3 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 83 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS4 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS4 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 94 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS5 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS5 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 95 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS6 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS6 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 94 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS7 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS7 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 97 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS8 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS8 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 93 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS9 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_PURCHASE
- BR1_TS9 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_PURCHASE
- BR1_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 160 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS10 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_PURCHASE
- BR1_TS10 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_PURCHASE
- BR1_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 157 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 151 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 151 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 154 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 154 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 154 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 154 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 153 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 154 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS19 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_AUTH_ONLY
- BR1_TS19 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_AUTH_ONLY
- BR1_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 153 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS20 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_AUTH_ONLY
- BR1_TS20 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_AUTH_ONLY
- BR1_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 156 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS21 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR1_TS21 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR1_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 164 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS22 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR1_TS22 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR1_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 164 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS23 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR1_TS23 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR1_TS23 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS23 : TEMPLATE_NOT_FOR_SCENARIO: 165 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS24 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR1_TS24 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR1_TS24 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS24 : TEMPLATE_NOT_FOR_SCENARIO: 164 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS25 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR1_TS25 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR1_TS25 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS25 : TEMPLATE_NOT_FOR_SCENARIO: 165 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS26 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR1_TS26 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR1_TS26 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS26 : TEMPLATE_NOT_FOR_SCENARIO: 165 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS27 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR1_TS27 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR1_TS27 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS27 : TEMPLATE_NOT_FOR_SCENARIO: 165 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS28 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR1_TS28 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR1_TS28 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS28 : TEMPLATE_NOT_FOR_SCENARIO: 165 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS29 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR1_TS29 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR1_TS29 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS29 : TEMPLATE_NOT_FOR_SCENARIO: 167 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS30 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR1_TS30 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR1_TS30 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS30 : TEMPLATE_NOT_FOR_SCENARIO: 167 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS31 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR1_TS31 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR1_TS31 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS31 : TEMPLATE_NOT_FOR_SCENARIO: 168 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS32 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR1_TS32 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR1_TS32 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS32 : TEMPLATE_NOT_FOR_SCENARIO: 168 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS33 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR1_TS33 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR1_TS33 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS33 : TEMPLATE_NOT_FOR_SCENARIO: 168 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS34 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR1_TS34 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR1_TS34 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS34 : TEMPLATE_NOT_FOR_SCENARIO: 168 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS35 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR1_TS35 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR1_TS35 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS35 : TEMPLATE_NOT_FOR_SCENARIO: 168 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS36 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR1_TS36 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR1_TS36 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS36 : TEMPLATE_NOT_FOR_SCENARIO: 168 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS47 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS47 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS47 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS47 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS48 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS48 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS48 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS48 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS49 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS49 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS49 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS49 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS50 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS50 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS50 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS50 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS51 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS51 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS51 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS51 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS52 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS52 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS52 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS52 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS53 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS53 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS53 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS53 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS54 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS54 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS54 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS54 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS55 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS55 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS55 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS55 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS56 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS56 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS56 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS56 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS57 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS57 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS57 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS57 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS58 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS58 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS58 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS58 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS59 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS59 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS59 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS59 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS60 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS60 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR1_TS60 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS60 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS71 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS71 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS71 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS71 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS72 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS72 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS72 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS72 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS73 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS73 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS73 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS73 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS74 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS74 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS74 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS74 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS75 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS75 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS75 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS75 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS76 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS76 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS76 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS76 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS77 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS77 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS77 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS77 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS78 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS78 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS78 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS78 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS79 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS79 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS79 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS79 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS80 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS80 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS80 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS80 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS81 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS81 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS81 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS81 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS82 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS82 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS82 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS82 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS83 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS83 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS83 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS83 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS84 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS84 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS84 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS84 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS85 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS85 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS85 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS85 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS86 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS86 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS86 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS86 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS87 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS87 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS87 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS87 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS88 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS88 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS88 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS88 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS89 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS89 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS89 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS89 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS90 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS90 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS90 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS90 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS91 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS91 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR1_TS91 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS91 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS140 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS140 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS140 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS140 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS141 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS141 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS141 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS141 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS142 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS142 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS142 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS142 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS143 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS143 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS143 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS143 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS144 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS144 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS144 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS144 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS145 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS145 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS145 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS145 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS146 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS146 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS146 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS146 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS147 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS147 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS147 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS147 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS148 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS148 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS148 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS148 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS149 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS149 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS149 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS149 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS150 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS150 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS150 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS150 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS151 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS151 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS151 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS151 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS152 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS152 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS152 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS152 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS153 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS153 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS153 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS153 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS154 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS154 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS154 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS154 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS155 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS155 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS155 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS155 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS156 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS156 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS156 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS156 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS157 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS157 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS157 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS157 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS158 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS158 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS158 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS158 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS159 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS159 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS159 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS159 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS160 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS160 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR1_TS160 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS160 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS161 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS161 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS161 G-VF-bde6da21d3: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS161 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS161 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS162 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS162 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS162 G-VF-bde6da21d3: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS162 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS162 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS163 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS163 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS163 G-VF-bde6da21d3: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS163 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS163 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS164 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS164 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS164 G-VF-bde6da21d3: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS164 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS164 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS165 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS165 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS165 G-VF-bde6da21d3: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS165 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS165 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS166 G-VF-08cf228c6b: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS166 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS166 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS167 G-VF-08cf228c6b: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS167 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS167 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS168 G-VF-08cf228c6b: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS168 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS168 : TEMPLATE_NOT_FOR_SCENARIO: 26 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS169 G-VF-08cf228c6b: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS169 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS169 : TEMPLATE_NOT_FOR_SCENARIO: 26 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS170 G-VF-08cf228c6b: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS170 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS170 : TEMPLATE_NOT_FOR_SCENARIO: 26 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS171 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS171 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS171 G-VF-bde6da21d3: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR1_TS171 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS171 : TEMPLATE_NOT_FOR_SCENARIO: 29 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS172 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS172 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS172 G-VF-bde6da21d3: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR1_TS172 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS172 : TEMPLATE_NOT_FOR_SCENARIO: 29 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS173 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS173 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS173 G-VF-bde6da21d3: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR1_TS173 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS173 : TEMPLATE_NOT_FOR_SCENARIO: 30 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS174 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS174 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS174 G-VF-bde6da21d3: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR1_TS174 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS174 : TEMPLATE_NOT_FOR_SCENARIO: 30 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS175 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS175 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS175 G-VF-bde6da21d3: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR1_TS175 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS175 : TEMPLATE_NOT_FOR_SCENARIO: 30 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS37 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS38 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS39 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS40 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS41 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS42 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS43 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS44 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS45 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS46 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS61 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS62 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS63 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS64 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS65 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS66 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS67 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS68 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS69 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS70 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS92 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS93 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS94 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS95 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS96 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS97 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS98 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS99 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS100 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS101 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS102 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS103 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS104 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS105 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS106 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS107 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS108 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS109 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS110 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS111 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS112 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS113 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS114 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS115 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS116 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS117 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS118 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS119 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS120 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS121 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS122 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS123 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS124 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS125 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS126 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS127 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS128 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS129 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS130 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS131 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS132 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS133 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS134 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS135 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS136 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS137 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS138 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS139 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS176 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS177 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS178 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS179 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS180 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS181 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS182 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS183 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS184 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS185 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS186 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS187 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS188 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS189 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS190 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS191 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS192 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS193 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS194 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS195 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS196 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS197 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS198 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS199 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS200 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS201 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS202 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS203 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS204 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS205 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS206 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS207 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS208 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS209 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS210 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS211 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS212 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS213 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS214 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS215 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS216 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS217 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS218 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS219 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS220 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS221 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS222 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS223 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS224 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS225 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS226 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS227 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS228 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS229 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS230 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS231 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

34 of 34 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (59)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-MAGSTRIPE@MCC_5542 | S-MCC_5542-01: a leg category is not CAT-allowed (p.83) |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | S-MCC_5542-01: a leg category is not CAT-allowed (p.83) |
| scenario_without_test_cases | TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | S-MCC_5542-01: a leg category is not CAT-allowed (p.83) |

## Validation findings

- T3_entry_lifecycle: TC-000108 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000109 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000110 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000111 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000113 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000114 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000114 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000114 step 4: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000115 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000116 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-000307 step 1: required Segment 123 not populated
- T3_entry_lifecycle: TC-000387 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000388 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000389 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000389 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000390 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000390 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000391 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000392 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000393 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000395 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000395 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000396 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000397 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000399 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000522 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000523 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-000579 step 1: required Segment 104 not populated
- T4_required_segment: TC-000585 step 1: required Segment 104 not populated
- T4_required_segment: TC-000591 step 1: required Segment 104 not populated
- T3_entry_lifecycle: TC-000592 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-000597 step 1: required Segment 104 not populated
- T4_required_segment: TC-000603 step 1: required Segment 104 not populated
- T3_entry_lifecycle: TC-000630 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000631 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000632 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000632 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000633 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000634 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000635 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000637 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000637 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- no_baseline: scenario TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACT@MCC_5542 (BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contact Chip) has test cases but no positive baseline
- no_baseline: scenario TS-ATL105-CREDIT-AMERICAN_EXPRESS-PURCHASE-EMV_CONTACTLESS@MCC_5542 (BUYPASS ATL105 American Express Credit Purchase/Capture – EMV Contactless Chip) has test cases but no positive baseline
