# Test cases - BR1 BUYPASS ATL105 MasterCard Credit

Build `mastercard-credit-generated-942cca839b`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.2.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 196 |
| Test cases | 839 |
| By status | needs_client_input: 618, requires_review: 84, blocked_verification: 2, pending_sme: 134, ready: 1 |
| By polarity | Positive: 569, Negative: 269, Boundary: 1 |
| Verification | PASS: 837, REJECT: 2 |
| Verification level | PASS: 837, REJECT: 2 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | ASSERT: 405, FLAG: 182, INFER: 252 |
| Scenarios with test cases | 100 / 196 |
| Validation | passed |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 188 |
| alternate_path Alternate path | 6 |
| single_rule_broken Single rule broken | 116 |
| decision_table Decision table | 24 |
| valid_flow Valid flow | 165 |
| invalid_transition Invalid state transition | 70 |
| fault_recovery Fault / recovery | 26 |
| idempotency_retry Idempotency / duplicate / retry | 8 |
| running_total Running total / state | 74 |
| pairwise Interaction (pairwise) | 14 |
| response_check Response / oracle check | 129 |
| time_based Time-based | 10 |
| issuer_outcome Issuer outcome | 9 |

## BR1 BUYPASS ATL105 MasterCard Credit


### BR1_TS1 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS1_TC1 | TC-009729 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Variable Information one byte over its documented maximum length → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | needs_client_input |
| BR1_TS1_TC2 | TC-009732 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Chip Data one byte over its documented maximum length → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | needs_client_input |
| BR1_TS1_TC3 | TC-009727 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined | single_rule_broken | EMV Financial Transaction Request | 1 (FLAG) | needs_client_input |
| BR1_TS1_TC4 | TC-008853 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS1_TC5 | TC-008854 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS1_TC6 | TC-008855 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS1_TC7 | TC-008856 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with User Data Information → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS1_TC8 | TC-008857 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS1_TC9 | TC-008858 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS1_TC10 | TC-008859 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS1_TC11 | TC-008860 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Final Amount Indicator → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS1_TC12 | TC-008861 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Country Subdivision → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS1_TC13 | TC-008862 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS1_TC14 | TC-008863 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Real Time Account Updater Request Data → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS1_TC15 | TC-008864 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "13" → approved [about 'Field is optional with value 'Y' if merchant'] | alternate_path | 0 | 1: 0 (ASSERT) | requires_review |
| BR1_TS1_TC16 | TC-008865 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "13" → approved [about 'If transaction must be debit only'] | alternate_path | 0 | 1: 0 (ASSERT) | requires_review |
| BR1_TS1_TC17 | TC-008866 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "23" → approved | alternate_path | 0 | 1: 0 (ASSERT) | requires_review |
| BR1_TS1_TC18 | TC-008867 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 0 -> 8 | 1: 0 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS1_TC19 | TC-008868 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 0 -> 8 | 1: 0 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS1_TC20 | TC-008869 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 0 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS1_TC21 | TC-008870 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 0 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS1_TC22 | TC-008871 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cof = initial → approved | decision_table | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS1_TC23 | TC-008872 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS1_TC24 | TC-008873 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with incremental = original → approved | decision_table | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS1_TC25 | TC-008874 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS1_TC26 | TC-008875 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] | valid_flow | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS1_TC27 | TC-008876 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (FLAG) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS1_TC28 | TC-008877 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (FLAG) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS1_TC29 | TC-008878 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 0 -> Z -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS1_TC30 | TC-008879 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) | invalid_transition | 0 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS1_TC31 | TC-008880 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS1_TC32 | TC-008881 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS1_TC33 | TC-008882 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] | fault_recovery | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS1_TC34 | TC-008883 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved | idempotency_retry | 0 -> Z -> Z -> Z | 1: no response expected ; 2: no response expected ; 3: no response expected ; 4: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS1_TC35 | TC-008884 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS1_TC36 | TC-008885 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals include it) → approved | running_total | 0 -> 990 | 1: 0 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS1_TC37 | TC-008886 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with online pin → approved | pairwise | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS1_TC38 | TC-008887 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved [about 'All EMV Financial Transaction Responses contain Data Section'] | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS1_TC39 | TC-008888 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved [about 'All chip data elements in the authorization response'] | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS1_TC40 | TC-008889 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved [about 'A maximum of one Issuer Script'] | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS1_TC41 | TC-008890 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (Real Time Account Updater Response Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS1_TC42 | TC-008891 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (Transaction Attributes Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS1_TC43 | TC-008892 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined | response_check | 0 | 1: 1 (ASSERT) | needs_client_input |
| BR1_TS1_TC44 | TC-008893 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS1_TC45 | TC-008894 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 0 | 1: 4 (ASSERT) | needs_client_input |
| BR1_TS1_TC46 | TC-008895 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with AVS or NVS or Both Information (match), result returned → approved | response_check | 0 | 1: 4 (ASSERT) | needs_client_input |

### BR1_TS2 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS2_TC1 | TC-009728 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture CA Public Key File Checksum exactly at its documented maximum length (25 bytes) is accepted → approved | single_rule_broken | EMV Financial Transaction Request | 0 (ASSERT) | needs_client_input |
| BR1_TS2_TC2 | TC-008896 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS2_TC3 | TC-008897 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS2_TC4 | TC-008898 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS2_TC5 | TC-008899 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with User Data Information → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS2_TC6 | TC-008900 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS2_TC7 | TC-008901 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS2_TC8 | TC-008902 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS2_TC9 | TC-008903 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Final Amount Indicator → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS2_TC10 | TC-008904 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Country Subdivision → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS2_TC11 | TC-008905 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS2_TC12 | TC-008906 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Real Time Account Updater Request Data → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS2_TC13 | TC-008907 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "13" → approved [about 'Field is optional with value 'Y' if merchant'] | alternate_path | 0 | 1: 0 (ASSERT) | requires_review |
| BR1_TS2_TC14 | TC-008908 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "13" → approved [about 'If transaction must be debit only'] | alternate_path | 0 | 1: 0 (ASSERT) | requires_review |
| BR1_TS2_TC15 | TC-008909 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "23" → approved | alternate_path | 0 | 1: 0 (ASSERT) | requires_review |
| BR1_TS2_TC16 | TC-008910 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 0 -> 8 | 1: 0 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS2_TC17 | TC-008911 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 0 -> 8 | 1: 0 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS2_TC18 | TC-008912 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 0 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS2_TC19 | TC-008913 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 0 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS2_TC20 | TC-008914 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cof = initial → approved | decision_table | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS2_TC21 | TC-008915 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS2_TC22 | TC-008916 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS2_TC23 | TC-008917 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with incremental = original → approved | decision_table | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS2_TC24 | TC-008918 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS2_TC25 | TC-008919 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] | valid_flow | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS2_TC26 | TC-008920 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (FLAG) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS2_TC27 | TC-008921 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (FLAG) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS2_TC28 | TC-008922 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 0 -> Z -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS2_TC29 | TC-008923 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) | invalid_transition | 0 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS2_TC30 | TC-008924 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS2_TC31 | TC-008925 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS2_TC32 | TC-008926 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] | fault_recovery | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS2_TC33 | TC-008927 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent → approved | idempotency_retry | 0 -> Z -> Z -> Z | 1: no response expected ; 2: no response expected ; 3: no response expected ; 4: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS2_TC34 | TC-008928 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS2_TC35 | TC-008929 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals include it) → approved | running_total | 0 -> 990 | 1: 0 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS2_TC36 | TC-008930 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved [about 'All chip data elements in the authorization response'] | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS2_TC37 | TC-008931 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved [about 'A maximum of one Issuer Script'] | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS2_TC38 | TC-008932 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (Real Time Account Updater Response Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS2_TC39 | TC-008933 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (Transaction Attributes Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS2_TC40 | TC-008934 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined | response_check | 0 | 1: 1 (ASSERT) | needs_client_input |
| BR1_TS2_TC41 | TC-008935 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS2_TC42 | TC-008936 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 0 | 1: 4 (ASSERT) | needs_client_input |
| BR1_TS2_TC43 | TC-008937 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with AVS or NVS or Both Information (match), result returned → approved | response_check | 0 | 1: 4 (ASSERT) | needs_client_input |

### BR1_TS3 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS3_TC1 | TC-008938 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Transaction Link Identifier) → approved | happy_path | 0 -> 8 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS3_TC2 | TC-008939 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Universal Unique Identifier) → approved | happy_path | 0 -> 8 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS3_TC3 | TC-008940 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS3_TC4 | TC-008942 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS3_TC5 | TC-008943 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with User Data Information → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS3_TC6 | TC-008944 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS3_TC7 | TC-008946 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS3_TC8 | TC-008947 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Country Subdivision → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS3_TC9 | TC-008948 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS3_TC10 | TC-008949 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Real Time Account Updater Request Data → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS3_TC11 | TC-008953 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 0 -> 8 | 1: 0 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS3_TC12 | TC-008954 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 0 -> 8 | 1: 0 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS3_TC13 | TC-008955 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 0 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS3_TC14 | TC-008956 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 0 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS3_TC15 | TC-008957 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cof = initial → approved | decision_table | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS3_TC16 | TC-008959 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with incremental = original → approved | decision_table | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS3_TC17 | TC-008960 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | blocked_verification |
| BR1_TS3_TC18 | TC-008961 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS3_TC19 | TC-008962 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] | valid_flow | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS3_TC20 | TC-008963 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (FLAG) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS3_TC21 | TC-008964 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (FLAG) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS3_TC22 | TC-008965 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 0 -> Z -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS3_TC23 | TC-008966 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) | invalid_transition | 0 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS3_TC24 | TC-008967 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS3_TC25 | TC-008968 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS3_TC26 | TC-008969 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] | fault_recovery | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS3_TC27 | TC-008970 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved | idempotency_retry | 0 -> Z -> Z -> Z | 1: no response expected ; 2: no response expected ; 3: no response expected ; 4: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS3_TC28 | TC-008971 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS3_TC29 | TC-008972 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | running_total | 0 -> 990 | 1: 0 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS3_TC30 | TC-008973 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture on a POS terminal with online pin → approved | pairwise | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS3_TC31 | TC-008974 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (Real Time Account Updater Response Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS3_TC32 | TC-008975 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (Transaction Attributes Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS3_TC33 | TC-008976 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined | response_check | 0 | 1: 1 (ASSERT) | needs_client_input |
| BR1_TS3_TC34 | TC-008977 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS3_TC35 | TC-008978 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 0 | 1: 4 (ASSERT) | needs_client_input |
| BR1_TS3_TC36 | TC-008979 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Account Verification with cof = initial (support to confirm) → approved | happy_path | A | 1: approved (any of 0, 2) (INFER) | requires_review |

### BR1_TS4 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS4_TC1 | TC-008980 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS4_TC2 | TC-008982 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS4_TC3 | TC-008983 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with User Data Information → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS4_TC4 | TC-008984 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS4_TC5 | TC-008986 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS4_TC6 | TC-008987 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Country Subdivision → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS4_TC7 | TC-008988 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS4_TC8 | TC-008989 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Real Time Account Updater Request Data → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS4_TC9 | TC-008993 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 0 -> 8 | 1: 0 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS4_TC10 | TC-008994 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 0 -> 8 | 1: 0 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS4_TC11 | TC-008995 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 0 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS4_TC12 | TC-008996 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 0 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS4_TC13 | TC-008997 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cof = initial → approved | decision_table | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS4_TC14 | TC-008999 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with incremental = original → approved | decision_table | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS4_TC15 | TC-009000 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | blocked_verification |
| BR1_TS4_TC16 | TC-009001 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS4_TC17 | TC-009002 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] | valid_flow | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS4_TC18 | TC-009003 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (FLAG) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS4_TC19 | TC-009004 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (FLAG) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS4_TC20 | TC-009005 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 0 -> Z -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS4_TC21 | TC-009006 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) | invalid_transition | 0 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS4_TC22 | TC-009007 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS4_TC23 | TC-009008 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS4_TC24 | TC-009009 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] | fault_recovery | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS4_TC25 | TC-009010 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent → approved | idempotency_retry | 0 -> Z -> Z -> Z | 1: no response expected ; 2: no response expected ; 3: no response expected ; 4: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS4_TC26 | TC-009011 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS4_TC27 | TC-009012 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals include it) → approved | running_total | 0 -> 990 | 1: 0 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS4_TC28 | TC-009013 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture on a POS terminal with online pin → approved | pairwise | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS4_TC29 | TC-009014 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (Real Time Account Updater Response Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS4_TC30 | TC-009015 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (Transaction Attributes Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS4_TC31 | TC-009016 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined | response_check | 0 | 1: 1 (ASSERT) | needs_client_input |
| BR1_TS4_TC32 | TC-009017 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS4_TC33 | TC-009018 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 0 | 1: 4 (ASSERT) | needs_client_input |

### BR1_TS5 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS5_TC1 | TC-009019 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS5_TC2 | TC-009021 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS5_TC3 | TC-009022 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with User Data Information → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS5_TC4 | TC-009023 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS5_TC5 | TC-009025 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS5_TC6 | TC-009026 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Country Subdivision → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS5_TC7 | TC-009027 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS5_TC8 | TC-009028 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Real Time Account Updater Request Data → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS5_TC9 | TC-009032 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 0 -> 8 | 1: 0 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS5_TC10 | TC-009033 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 0 -> 8 | 1: 0 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS5_TC11 | TC-009034 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 0 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS5_TC12 | TC-009035 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 0 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS5_TC13 | TC-009036 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cof = initial → approved | decision_table | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS5_TC14 | TC-009038 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with incremental = original → approved | decision_table | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS5_TC15 | TC-009040 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS5_TC16 | TC-009041 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] | valid_flow | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS5_TC17 | TC-009042 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (FLAG) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS5_TC18 | TC-009043 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (FLAG) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS5_TC19 | TC-009044 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 0 -> Z -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS5_TC20 | TC-009045 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) | invalid_transition | 0 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS5_TC21 | TC-009046 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS5_TC22 | TC-009047 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS5_TC23 | TC-009048 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] | fault_recovery | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS5_TC24 | TC-009049 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent → approved | idempotency_retry | 0 -> Z -> Z -> Z | 1: no response expected ; 2: no response expected ; 3: no response expected ; 4: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS5_TC25 | TC-009050 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS5_TC26 | TC-009051 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals include it) → approved | running_total | 0 -> 990 | 1: 0 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS5_TC27 | TC-009052 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture on a POS terminal with online pin → approved | pairwise | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS5_TC28 | TC-009053 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (Real Time Account Updater Response Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS5_TC29 | TC-009054 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (Transaction Attributes Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS5_TC30 | TC-009055 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined | response_check | 0 | 1: 1 (ASSERT) | needs_client_input |
| BR1_TS5_TC31 | TC-009056 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS5_TC32 | TC-009057 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 0 | 1: 4 (ASSERT) | needs_client_input |

### BR1_TS6 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS6_TC1 | TC-009059 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS6_TC2 | TC-009061 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS6_TC3 | TC-009062 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with User Data Information → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS6_TC4 | TC-009063 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS6_TC5 | TC-009065 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS6_TC6 | TC-009066 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Country Subdivision → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS6_TC7 | TC-009067 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS6_TC8 | TC-009068 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Real Time Account Updater Request Data → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS6_TC9 | TC-009072 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 0 -> 8 | 1: 0 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS6_TC10 | TC-009073 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 0 -> 8 | 1: 0 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS6_TC11 | TC-009074 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 0 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS6_TC12 | TC-009075 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 0 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS6_TC13 | TC-009076 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with cof = initial → approved | decision_table | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS6_TC14 | TC-009078 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with incremental = original → approved | decision_table | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS6_TC15 | TC-009079 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS6_TC16 | TC-009080 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] | valid_flow | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS6_TC17 | TC-009081 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (FLAG) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS6_TC18 | TC-009082 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (FLAG) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS6_TC19 | TC-009083 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 0 -> Z -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS6_TC20 | TC-009084 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) | invalid_transition | 0 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS6_TC21 | TC-009085 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS6_TC22 | TC-009086 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS6_TC23 | TC-009087 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] | fault_recovery | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS6_TC24 | TC-009088 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent → approved | idempotency_retry | 0 -> Z -> Z -> Z | 1: no response expected ; 2: no response expected ; 3: no response expected ; 4: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS6_TC25 | TC-009089 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS6_TC26 | TC-009090 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals include it) → approved | running_total | 0 -> 990 | 1: 0 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS6_TC27 | TC-009091 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture on a POS terminal with online pin → approved | pairwise | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS6_TC28 | TC-009092 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (Real Time Account Updater Response Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS6_TC29 | TC-009093 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (Transaction Attributes Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS6_TC30 | TC-009094 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined | response_check | 0 | 1: 1 (ASSERT) | needs_client_input |
| BR1_TS6_TC31 | TC-009095 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS6_TC32 | TC-009096 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 0 | 1: 4 (ASSERT) | needs_client_input |

### BR1_TS7 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS7_TC1 | TC-009098 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal (Purchase Reversal with Suspected Fraud Reversal Indicator Information) → approved | happy_path | 0 -> 8 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS7_TC2 | TC-009099 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS7_TC3 | TC-009101 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS7_TC4 | TC-009102 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with User Data Information → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS7_TC5 | TC-009103 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS7_TC6 | TC-009105 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS7_TC7 | TC-009106 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with Country Subdivision → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS7_TC8 | TC-009107 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS7_TC9 | TC-009108 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS7_TC10 | TC-009112 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 0 -> 8 | 1: 0 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS7_TC11 | TC-009113 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 0 -> 8 | 1: 0 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS7_TC12 | TC-009114 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 0 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS7_TC13 | TC-009115 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 0 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS7_TC14 | TC-009116 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with incremental = original → approved | decision_table | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS7_TC15 | TC-009117 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with special payment = I → approved | decision_table | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS7_TC16 | TC-009118 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with special payment = R → approved | decision_table | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS7_TC17 | TC-009119 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS7_TC18 | TC-009120 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] | valid_flow | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS7_TC19 | TC-009121 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (FLAG) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS7_TC20 | TC-009122 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (FLAG) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS7_TC21 | TC-009123 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 0 -> Z -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS7_TC22 | TC-009124 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) | invalid_transition | 0 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS7_TC23 | TC-009125 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS7_TC24 | TC-009126 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS7_TC25 | TC-009127 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] | fault_recovery | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS7_TC26 | TC-009128 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal x3 resent → approved | idempotency_retry | 0 -> Z -> Z -> Z | 1: no response expected ; 2: no response expected ; 3: no response expected ; 4: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS7_TC27 | TC-009129 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS7_TC28 | TC-009130 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals include it) → approved | running_total | 0 -> 990 | 1: 0 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS7_TC29 | TC-009131 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (Real Time Account Updater Response Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS7_TC30 | TC-009132 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (Transaction Attributes Segment returned) → approved [about 'When initiating MIT recurring transaction, transaction'] | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS7_TC31 | TC-009134 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (card issuer declines) → declined | response_check | 0 | 1: 1 (ASSERT) | needs_client_input |
| BR1_TS7_TC32 | TC-009135 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS7_TC33 | TC-009136 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 0 | 1: 4 (ASSERT) | needs_client_input |
| BR1_TS7_TC34 | TC-009137 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS7_TC35 | TC-009138 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (no match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |

### BR1_TS8 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS8_TC1 | TC-009139 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS8_TC2 | TC-009141 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS8_TC3 | TC-009142 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with User Data Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS8_TC4 | TC-009143 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS8_TC5 | TC-009145 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS8_TC6 | TC-009146 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Country Subdivision → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS8_TC7 | TC-009147 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS8_TC8 | TC-009148 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Real Time Account Updater Request Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS8_TC9 | TC-009152 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 0 -> 8 | 1: 0 (ASSERT) ; 2: 1 (FLAG) | pending_sme |
| BR1_TS8_TC10 | TC-009153 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 0 -> 8 | 1: 0 (ASSERT) ; 2: 1 (FLAG) | pending_sme |
| BR1_TS8_TC11 | TC-009154 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 0 -> Z | 1: no response expected ; 2: 1 (FLAG) | pending_sme |
| BR1_TS8_TC12 | TC-009155 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 0 -> Z | 1: no response expected ; 2: 1 (FLAG) | pending_sme |
| BR1_TS8_TC13 | TC-009156 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cof = initial → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS8_TC14 | TC-009158 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with incremental = original → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS8_TC15 | TC-009159 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | pending_sme |
| BR1_TS8_TC16 | TC-009160 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] | valid_flow | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | pending_sme |
| BR1_TS8_TC17 | TC-009161 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (FLAG) ; 2: approved (any of 0, 2) (INFER) | pending_sme |
| BR1_TS8_TC18 | TC-009162 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (FLAG) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS8_TC19 | TC-009163 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 0 -> Z -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR1_TS8_TC20 | TC-009164 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) | invalid_transition | 0 -> Z | 1: no response expected ; 2: 1 (FLAG) | pending_sme |
| BR1_TS8_TC21 | TC-009165 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (answered late, then Time-out Reversal) → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | pending_sme |
| BR1_TS8_TC22 | TC-009166 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (late_response), then Time-out Reversal (late partial approval, then Time-out Reversal) → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | pending_sme |
| BR1_TS8_TC23 | TC-009167 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] | fault_recovery | 0 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | pending_sme |
| BR1_TS8_TC24 | TC-009168 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent → approved | idempotency_retry | 0 -> Z -> Z -> Z | 1: no response expected ; 2: no response expected ; 3: no response expected ; 4: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | pending_sme |
| BR1_TS8_TC25 | TC-009169 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals include it) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS8_TC26 | TC-009170 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals include it) → approved | running_total | 0 -> 990 | 1: 0 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS8_TC27 | TC-009171 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture on a POS terminal with online pin → approved | pairwise | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS8_TC28 | TC-009172 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (Real Time Account Updater Response Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS8_TC29 | TC-009173 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (Transaction Attributes Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS8_TC30 | TC-009174 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined | response_check | 0 | 1: 1 (ASSERT) | pending_sme |
| BR1_TS8_TC31 | TC-009175 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS8_TC32 | TC-009176 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 0 | 1: 4 (ASSERT) | pending_sme |

### BR1_TS9 BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS9_TC1 | TC-009717 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase Required field Partial Approval Indicator omitted → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | needs_client_input |
| BR1_TS9_TC2 | TC-009177 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal (Mail/Phone Reversal with Transaction Link Identifier) → approved | happy_path | 6 -> C | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS9_TC3 | TC-009178 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal (Mail/Phone Reversal with Universal Unique Identifier) → approved | happy_path | 6 -> C | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS9_TC4 | TC-009179 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase → approved | happy_path | 6 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS9_TC5 | TC-009180 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 6 -> C | 1: 0 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS9_TC6 | TC-009181 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 6 -> C | 1: 0 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS9_TC7 | TC-009182 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 6 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS9_TC8 | TC-009183 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 6 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS9_TC9 | TC-009184 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase with incremental = original → approved | decision_table | 6 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS9_TC10 | TC-009185 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal → approved | valid_flow | 6 -> C | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS9_TC11 | TC-009186 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal → approved [technique Valid flow] | valid_flow | 6 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS9_TC12 | TC-009187 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 6 -> C -> C | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS9_TC13 | TC-009188 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 6 -> Z -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS9_TC14 | TC-009189 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal → approved [technique Fault / recovery] | fault_recovery | 6 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS9_TC15 | TC-009190 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal, then Totals Request (totals include it) → approved | running_total | 6 -> C -> 990 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS9_TC16 | TC-009191 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Totals Request (totals include it) → approved | running_total | 6 -> 990 | 1: 0 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS9_TC17 | TC-009192 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (card issuer declines) → declined | response_check | 6 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS10 BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Credential on File (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS10_TC1 | TC-009193 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase → approved | happy_path | 6 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS10_TC2 | TC-009194 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 6 -> C | 1: 0 (ASSERT) ; 2: 1 (FLAG) | pending_sme |
| BR1_TS10_TC3 | TC-009195 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 6 -> C | 1: 0 (ASSERT) ; 2: 1 (FLAG) | pending_sme |
| BR1_TS10_TC4 | TC-009196 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 6 -> Z | 1: no response expected ; 2: 1 (FLAG) | pending_sme |
| BR1_TS10_TC5 | TC-009197 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 6 -> Z | 1: no response expected ; 2: 1 (FLAG) | pending_sme |
| BR1_TS10_TC6 | TC-009198 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase with incremental = original → approved | decision_table | 6 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS10_TC7 | TC-009199 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal → approved | valid_flow | 6 -> C | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | pending_sme |
| BR1_TS10_TC8 | TC-009200 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal → approved [technique Valid flow] | valid_flow | 6 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | pending_sme |
| BR1_TS10_TC9 | TC-009201 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 6 -> C -> C | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR1_TS10_TC10 | TC-009202 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 6 -> Z -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR1_TS10_TC11 | TC-009203 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal → approved [technique Fault / recovery] | fault_recovery | 6 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | pending_sme |
| BR1_TS10_TC12 | TC-009204 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal, then Totals Request (totals include it) → approved | running_total | 6 -> C -> 990 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS10_TC13 | TC-009205 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Totals Request (totals include it) → approved | running_total | 6 -> 990 | 1: 0 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS10_TC14 | TC-009206 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (card issuer declines) → declined | response_check | 6 | 1: 1 (ASSERT) | pending_sme |

### BR1_TS11 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS11_TC1 | TC-009720 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only Required field EMV Chip Data Length sent empty → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | needs_client_input |
| BR1_TS11_TC2 | TC-009718 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only Partial Approval Indicator value not in its documented valid values → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | needs_client_input |
| BR1_TS11_TC3 | TC-009730 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only Variable Information Indicator value not in its documented valid values → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | needs_client_input |
| BR1_TS11_TC4 | TC-009207 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS11_TC5 | TC-009208 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only with Future Transaction Amount → approved | happy_path | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS11_TC6 | TC-009209 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 3 -> S | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS11_TC7 | TC-009210 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 3 -> S | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS11_TC8 | TC-009211 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS11_TC9 | TC-009212 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS11_TC10 | TC-009213 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS11_TC11 | TC-009214 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS11_TC12 | TC-009215 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved | valid_flow | 3 -> 0 -> 8 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS11_TC13 | TC-009216 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved | valid_flow | 3 -> 0 -> Z | 1: 2 (ASSERT) ; 2: no response expected ; 3: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS11_TC14 | TC-009217 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS11_TC15 | TC-009218 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS11_TC16 | TC-009219 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (FLAG) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS11_TC17 | TC-009220 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (FLAG) ; 2: 2 (ASSERT) | needs_client_input |
| BR1_TS11_TC18 | TC-009221 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS11_TC19 | TC-009222 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS11_TC20 | TC-009223 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS11_TC21 | TC-009224 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation after 24 hours, at the limit → approved | time_based | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | requires_review |
| BR1_TS11_TC22 | TC-009225 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation, then Totals Request (totals include it) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS11_TC23 | TC-009226 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS11_TC24 | TC-009227 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved | running_total | 3 -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS11_TC25 | TC-009228 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved | pairwise | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS11_TC26 | TC-009229 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | needs_client_input |
| BR1_TS11_TC27 | TC-009230 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only (card issuer declines) → declined | response_check | 3 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS12 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS12_TC1 | TC-009231 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS12_TC2 | TC-009232 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only with Future Transaction Amount → approved | happy_path | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS12_TC3 | TC-009233 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 3 -> S | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS12_TC4 | TC-009234 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 3 -> S | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS12_TC5 | TC-009235 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS12_TC6 | TC-009236 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS12_TC7 | TC-009237 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS12_TC8 | TC-009238 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS12_TC9 | TC-009239 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved | valid_flow | 3 -> 0 -> 8 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS12_TC10 | TC-009240 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved | valid_flow | 3 -> 0 -> Z | 1: 2 (ASSERT) ; 2: no response expected ; 3: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS12_TC11 | TC-009241 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS12_TC12 | TC-009242 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS12_TC13 | TC-009243 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (FLAG) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS12_TC14 | TC-009244 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (FLAG) ; 2: 2 (ASSERT) | needs_client_input |
| BR1_TS12_TC15 | TC-009245 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS12_TC16 | TC-009246 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS12_TC17 | TC-009247 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS12_TC18 | TC-009248 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation after 24 hours, at the limit → approved | time_based | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | requires_review |
| BR1_TS12_TC19 | TC-009249 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation, then Totals Request (totals include it) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS12_TC20 | TC-009250 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS12_TC21 | TC-009251 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals include it) → approved | running_total | 3 -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS12_TC22 | TC-009252 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved | pairwise | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS12_TC23 | TC-009253 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | needs_client_input |
| BR1_TS12_TC24 | TC-009254 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only (card issuer declines) → declined | response_check | 3 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS13 BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS13_TC1 | TC-009255 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (Cancellation with Transaction Link Identifier) → approved | happy_path | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS13_TC2 | TC-009256 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (Purchase/Capture with Transaction Link Identifier) → approved | happy_path | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS13_TC3 | TC-009257 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (Cancellation with Universal Unique Identifier) → approved | happy_path | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS13_TC4 | TC-009258 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (Purchase/Capture with Universal Unique Identifier) → approved | happy_path | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS13_TC5 | TC-009259 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS13_TC6 | TC-009260 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only with Future Transaction Amount → approved | happy_path | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS13_TC7 | TC-009261 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 3 -> S | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS13_TC8 | TC-009262 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 3 -> S | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS13_TC9 | TC-009263 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS13_TC10 | TC-009264 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS13_TC11 | TC-009265 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS13_TC12 | TC-009266 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS13_TC13 | TC-009267 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved | valid_flow | 3 -> 0 -> 8 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS13_TC14 | TC-009268 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved | valid_flow | 3 -> 0 -> Z | 1: 2 (ASSERT) ; 2: no response expected ; 3: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS13_TC15 | TC-009269 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS13_TC16 | TC-009270 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS13_TC17 | TC-009271 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (FLAG) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS13_TC18 | TC-009272 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (FLAG) ; 2: 2 (ASSERT) | needs_client_input |
| BR1_TS13_TC19 | TC-009273 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS13_TC20 | TC-009274 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation after 24 hours, at the limit → approved | time_based | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | requires_review |
| BR1_TS13_TC21 | TC-009275 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals include it) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS13_TC22 | TC-009276 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS13_TC23 | TC-009277 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved | running_total | 3 -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS13_TC24 | TC-009278 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | needs_client_input |
| BR1_TS13_TC25 | TC-009279 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only (card issuer declines) → declined | response_check | 3 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS14 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS14_TC1 | TC-009280 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS14_TC2 | TC-009281 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Future Transaction Amount → approved | happy_path | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS14_TC3 | TC-009282 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 3 -> S | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS14_TC4 | TC-009283 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 3 -> S | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS14_TC5 | TC-009284 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS14_TC6 | TC-009285 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS14_TC7 | TC-009286 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS14_TC8 | TC-009287 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS14_TC9 | TC-009288 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved | valid_flow | 3 -> 0 -> 8 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS14_TC10 | TC-009289 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved | valid_flow | 3 -> 0 -> Z | 1: 2 (ASSERT) ; 2: no response expected ; 3: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS14_TC11 | TC-009290 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS14_TC12 | TC-009291 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS14_TC13 | TC-009292 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (FLAG) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS14_TC14 | TC-009293 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (FLAG) ; 2: 2 (ASSERT) | needs_client_input |
| BR1_TS14_TC15 | TC-009294 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS14_TC16 | TC-009295 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation after 24 hours, at the limit → approved | time_based | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | requires_review |
| BR1_TS14_TC17 | TC-009296 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals include it) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS14_TC18 | TC-009297 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS14_TC19 | TC-009298 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals include it) → approved | running_total | 3 -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS14_TC20 | TC-009299 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | needs_client_input |
| BR1_TS14_TC21 | TC-009300 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined | response_check | 3 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS15 BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS15_TC1 | TC-009301 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS15_TC2 | TC-009302 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only with Future Transaction Amount → approved | happy_path | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS15_TC3 | TC-009303 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 3 -> S | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS15_TC4 | TC-009304 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 3 -> S | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS15_TC5 | TC-009305 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS15_TC6 | TC-009306 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS15_TC7 | TC-009307 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS15_TC8 | TC-009308 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS15_TC9 | TC-009309 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved | valid_flow | 3 -> 0 -> 8 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS15_TC10 | TC-009310 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved | valid_flow | 3 -> 0 -> Z | 1: 2 (ASSERT) ; 2: no response expected ; 3: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS15_TC11 | TC-009311 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS15_TC12 | TC-009312 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS15_TC13 | TC-009313 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (FLAG) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS15_TC14 | TC-009314 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (FLAG) ; 2: 2 (ASSERT) | needs_client_input |
| BR1_TS15_TC15 | TC-009315 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS15_TC16 | TC-009316 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation after 24 hours, at the limit → approved | time_based | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | requires_review |
| BR1_TS15_TC17 | TC-009317 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals include it) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS15_TC18 | TC-009318 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS15_TC19 | TC-009319 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals include it) → approved | running_total | 3 -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS15_TC20 | TC-009320 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | needs_client_input |
| BR1_TS15_TC21 | TC-009321 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined | response_check | 3 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS16 BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS16_TC1 | TC-009322 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS16_TC2 | TC-009323 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only with Future Transaction Amount → approved | happy_path | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS16_TC3 | TC-009324 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 3 -> S | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS16_TC4 | TC-009325 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 3 -> S | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS16_TC5 | TC-009326 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS16_TC6 | TC-009327 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS16_TC7 | TC-009328 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS16_TC8 | TC-009329 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS16_TC9 | TC-009330 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved | valid_flow | 3 -> 0 -> 8 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS16_TC10 | TC-009331 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved | valid_flow | 3 -> 0 -> Z | 1: 2 (ASSERT) ; 2: no response expected ; 3: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS16_TC11 | TC-009332 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS16_TC12 | TC-009333 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS16_TC13 | TC-009334 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (FLAG) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS16_TC14 | TC-009335 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (FLAG) ; 2: 2 (ASSERT) | needs_client_input |
| BR1_TS16_TC15 | TC-009336 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS16_TC16 | TC-009337 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation after 24 hours, at the limit → approved | time_based | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | requires_review |
| BR1_TS16_TC17 | TC-009338 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals include it) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS16_TC18 | TC-009339 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS16_TC19 | TC-009340 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals include it) → approved | running_total | 3 -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS16_TC20 | TC-009341 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | needs_client_input |
| BR1_TS16_TC21 | TC-009342 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined | response_check | 3 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS17 BUYPASS ATL105 MasterCard Credit Authorization Only – Credential on File (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS17_TC1 | TC-009343 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS17_TC2 | TC-009344 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only with Future Transaction Amount → approved | happy_path | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS17_TC3 | TC-009345 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 3 -> S | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS17_TC4 | TC-009346 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 3 -> S | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS17_TC5 | TC-009347 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS17_TC6 | TC-009348 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS17_TC7 | TC-009349 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS17_TC8 | TC-009350 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS17_TC9 | TC-009351 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved | valid_flow | 3 -> 0 -> 8 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS17_TC10 | TC-009352 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved | valid_flow | 3 -> 0 -> Z | 1: 2 (ASSERT) ; 2: no response expected ; 3: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS17_TC11 | TC-009353 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS17_TC12 | TC-009354 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS17_TC13 | TC-009355 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (FLAG) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS17_TC14 | TC-009356 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (FLAG) ; 2: 2 (ASSERT) | needs_client_input |
| BR1_TS17_TC15 | TC-009357 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS17_TC16 | TC-009358 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation after 72 hours, at the limit → approved | time_based | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | requires_review |
| BR1_TS17_TC17 | TC-009359 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation, then Totals Request (totals include it) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS17_TC18 | TC-009360 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS17_TC19 | TC-009361 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals include it) → approved | running_total | 3 -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS17_TC20 | TC-009362 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | needs_client_input |
| BR1_TS17_TC21 | TC-009363 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only (card issuer declines) → declined | response_check | 3 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS18 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS18_TC1 | TC-009364 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR1_TS18_TC2 | TC-009365 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Future Transaction Amount → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR1_TS18_TC3 | TC-009366 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 3 -> S | 1: 2 (ASSERT) ; 2: 1 (FLAG) | pending_sme |
| BR1_TS18_TC4 | TC-009367 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 3 -> S | 1: 2 (ASSERT) ; 2: 1 (FLAG) | pending_sme |
| BR1_TS18_TC5 | TC-009368 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (FLAG) | pending_sme |
| BR1_TS18_TC6 | TC-009369 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (FLAG) | pending_sme |
| BR1_TS18_TC7 | TC-009370 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | pending_sme |
| BR1_TS18_TC8 | TC-009371 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS18_TC9 | TC-009372 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved | valid_flow | 3 -> 0 -> 8 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 0, 2) (INFER) | pending_sme |
| BR1_TS18_TC10 | TC-009373 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved | valid_flow | 3 -> 0 -> Z | 1: 2 (ASSERT) ; 2: no response expected ; 3: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | pending_sme |
| BR1_TS18_TC11 | TC-009374 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS18_TC12 | TC-009375 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS18_TC13 | TC-009376 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (FLAG) ; 2: approved (any of 0, 2) (INFER) | pending_sme |
| BR1_TS18_TC14 | TC-009377 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (FLAG) ; 2: 2 (ASSERT) | pending_sme |
| BR1_TS18_TC15 | TC-009378 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR1_TS18_TC16 | TC-009379 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation after 24 hours, at the limit → approved | time_based | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | pending_sme |
| BR1_TS18_TC17 | TC-009380 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals include it) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS18_TC18 | TC-009381 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals include it) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS18_TC19 | TC-009382 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals include it) → approved | running_total | 3 -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS18_TC20 | TC-009383 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR1_TS18_TC21 | TC-009384 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined | response_check | 3 | 1: 1 (ASSERT) | pending_sme |

### BR1_TS19 BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS19_TC1 | TC-009385 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only → approved | happy_path | B | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS19_TC2 | TC-009386 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) | single_rule_broken | B -> S | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS19_TC3 | TC-009387 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | B -> S | 1: 2 (ASSERT) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS19_TC4 | TC-009388 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) | single_rule_broken | B -> 6 | 1: 2 (ASSERT) ; 2: 1 (FLAG) | requires_review |
| BR1_TS19_TC5 | TC-009389 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | B -> 6 | 1: 2 (ASSERT) ; 2: 1 (FLAG) | requires_review |
| BR1_TS19_TC6 | TC-009390 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Cancellation → approved | valid_flow | B -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS19_TC7 | TC-009391 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase → approved | valid_flow | B -> 6 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | requires_review |
| BR1_TS19_TC8 | TC-009392 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | B -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS19_TC9 | TC-009393 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Cancellation after 24 hours, at the limit → approved | time_based | B -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | requires_review |
| BR1_TS19_TC10 | TC-009394 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Cancellation, then Totals Request (totals include it) → approved | running_total | B -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS19_TC11 | TC-009395 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase, then Totals Request (totals include it) → approved | running_total | B -> 6 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS19_TC12 | TC-009396 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Totals Request (totals include it) → approved | running_total | B -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS19_TC13 | TC-009397 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase (card issuer declines) → declined | response_check | B -> 6 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | needs_client_input |
| BR1_TS19_TC14 | TC-009398 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only (card issuer declines) → declined | response_check | B | 1: 1 (ASSERT) | needs_client_input |
| BR1_TS19_TC15 | TC-009399 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns A (Address matches, ZIP does not) → issuer_decides | issuer_outcome | B | 1: issuer_decides (any of 0, 1, 2) (FLAG) | needs_client_input |
| BR1_TS19_TC16 | TC-009400 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns N (Neither ZIP nor address match) → issuer_decides | issuer_outcome | B | 1: issuer_decides (any of 0, 1, 2) (FLAG) | needs_client_input |
| BR1_TS19_TC17 | TC-009401 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns R (System unavailabl e, retry) → issuer_decides | issuer_outcome | B | 1: issuer_decides (any of 0, 1, 2) (FLAG) | needs_client_input |
| BR1_TS19_TC18 | TC-009402 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns S (AVS not supported) → issuer_decides | issuer_outcome | B | 1: issuer_decides (any of 0, 1, 2) (FLAG) | needs_client_input |
| BR1_TS19_TC19 | TC-009403 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns U (Information not available) → issuer_decides | issuer_outcome | B | 1: issuer_decides (any of 0, 1, 2) (FLAG) | needs_client_input |
| BR1_TS19_TC20 | TC-009404 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns W (For U.S., 9-digit ZIP matches, address does not. For non- US, ZIP matches, address does not) → issuer_decides | issuer_outcome | B | 1: issuer_decides (any of 0, 1, 2) (FLAG) | needs_client_input |
| BR1_TS19_TC21 | TC-009405 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns X (For U.S., all digits match. For non-U.S., ZIP and address match) → issuer_decides | issuer_outcome | B | 1: issuer_decides (any of 0, 1, 2) (FLAG) | needs_client_input |
| BR1_TS19_TC22 | TC-009406 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns Y (Address & 5-digit ZIP match) → issuer_decides | issuer_outcome | B | 1: issuer_decides (any of 0, 1, 2) (FLAG) | needs_client_input |
| BR1_TS19_TC23 | TC-009407 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sending avs = true, issuer returns Z (5-digit ZIP matches, address does not) → issuer_decides | issuer_outcome | B | 1: issuer_decides (any of 0, 1, 2) (FLAG) | needs_client_input |
| BR1_TS19_TC24 | TC-009408 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | needs_client_input |
| BR1_TS19_TC25 | TC-009409 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | needs_client_input |
| BR1_TS19_TC26 | TC-009410 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 02 (Magnetic Stripe, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | needs_client_input |
| BR1_TS19_TC27 | TC-009411 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 91 (Contactless Magnetic Stripe, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | needs_client_input |
| BR1_TS19_TC28 | TC-009412 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 79 (Chip Fallback, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | needs_client_input |
| BR1_TS19_TC29 | TC-009413 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 82 (Contactless Mobile Commerce Device, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | needs_client_input |

### BR1_TS20 BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Credential on File (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS20_TC1 | TC-009414 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only → approved | happy_path | B | 1: 2 (ASSERT) | pending_sme |
| BR1_TS20_TC2 | TC-009415 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Cancellation with Sequence Number different from the original → declined (to confirm) | single_rule_broken | B -> S | 1: 2 (ASSERT) ; 2: 1 (FLAG) | pending_sme |
| BR1_TS20_TC3 | TC-009416 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Cancellation with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | B -> S | 1: 2 (ASSERT) ; 2: 1 (FLAG) | pending_sme |
| BR1_TS20_TC4 | TC-009417 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase with Sequence Number different from the original → declined (to confirm) | single_rule_broken | B -> 6 | 1: 2 (ASSERT) ; 2: 1 (FLAG) | pending_sme |
| BR1_TS20_TC5 | TC-009418 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | B -> 6 | 1: 2 (ASSERT) ; 2: 1 (FLAG) | pending_sme |
| BR1_TS20_TC6 | TC-009419 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Cancellation → approved | valid_flow | B -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | pending_sme |
| BR1_TS20_TC7 | TC-009420 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase → approved | valid_flow | B -> 6 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS20_TC8 | TC-009421 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | B -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR1_TS20_TC9 | TC-009422 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Cancellation after 72 hours, at the limit → approved | time_based | B -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | pending_sme |
| BR1_TS20_TC10 | TC-009423 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Cancellation, then Totals Request (totals include it) → approved | running_total | B -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS20_TC11 | TC-009424 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase, then Totals Request (totals include it) → approved | running_total | B -> 6 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS20_TC12 | TC-009425 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Totals Request (totals include it) → approved | running_total | B -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS20_TC13 | TC-009426 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase (card issuer declines) → declined | response_check | B -> 6 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR1_TS20_TC14 | TC-009427 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only (card issuer declines) → declined | response_check | B | 1: 1 (ASSERT) | pending_sme |

### BR1_TS21 BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS21_TC1 | TC-009731 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return Variable Information Indicator one byte over its documented maximum length (3) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | needs_client_input |
| BR1_TS21_TC2 | TC-009428 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved | happy_path | 7 | 1: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS21_TC3 | TC-009429 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 7 -> U | 1: approved (any of 0, 2) (INFER) ; 2: 1 (FLAG) | requires_review |
| BR1_TS21_TC4 | TC-009430 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 7 -> U | 1: approved (any of 0, 2) (INFER) ; 2: 1 (FLAG) | requires_review |
| BR1_TS21_TC5 | TC-009431 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 0, 2) (INFER) | requires_review |
| BR1_TS21_TC6 | TC-009432 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 7 -> U -> U | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | requires_review |
| BR1_TS21_TC7 | TC-009433 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | running_total | 7 -> U -> 990 | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS21_TC8 | TC-009434 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals include it) → approved | running_total | 7 -> 990 | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS21_TC9 | TC-009435 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved | pairwise | 7 | 1: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS21_TC10 | TC-009436 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return (card issuer declines) → declined | response_check | 7 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS22 BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS22_TC1 | TC-009437 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved | happy_path | 7 | 1: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS22_TC2 | TC-009438 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 7 -> U | 1: approved (any of 0, 2) (INFER) ; 2: 1 (FLAG) | requires_review |
| BR1_TS22_TC3 | TC-009439 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 7 -> U | 1: approved (any of 0, 2) (INFER) ; 2: 1 (FLAG) | requires_review |
| BR1_TS22_TC4 | TC-009440 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 0, 2) (INFER) | requires_review |
| BR1_TS22_TC5 | TC-009441 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 7 -> U -> U | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | requires_review |
| BR1_TS22_TC6 | TC-009442 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | running_total | 7 -> U -> 990 | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS22_TC7 | TC-009443 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals include it) → approved | running_total | 7 -> 990 | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS22_TC8 | TC-009444 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved | pairwise | 7 | 1: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS22_TC9 | TC-009445 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return (card issuer declines) → declined | response_check | 7 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS23 BUYPASS ATL105 MasterCard Credit Merchandise Return – Magnetic Stripe (spec_implied)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS23_TC1 | TC-009446 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved | happy_path | 7 | 1: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS23_TC2 | TC-009447 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 7 -> U | 1: approved (any of 0, 2) (INFER) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS23_TC3 | TC-009448 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 7 -> U | 1: approved (any of 0, 2) (INFER) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS23_TC4 | TC-009449 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS23_TC5 | TC-009450 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 7 -> U -> U | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS23_TC6 | TC-009451 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | running_total | 7 -> U -> 990 | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS23_TC7 | TC-009452 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | running_total | 7 -> 990 | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS23_TC8 | TC-009453 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return (card issuer declines) → declined | response_check | 7 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS24 BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS24_TC1 | TC-009454 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (Void of a Merchandise Return with Transaction Link Identifier) → approved | happy_path | 7 -> U | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS24_TC2 | TC-009455 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (Void of a Merchandise Return with Universal Unique Identifier) → approved | happy_path | 7 -> U | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS24_TC3 | TC-009456 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved | happy_path | 7 | 1: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS24_TC4 | TC-009457 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 7 -> U | 1: approved (any of 0, 2) (INFER) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS24_TC5 | TC-009458 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 7 -> U | 1: approved (any of 0, 2) (INFER) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS24_TC6 | TC-009459 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS24_TC7 | TC-009460 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 7 -> U -> U | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS24_TC8 | TC-009461 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | running_total | 7 -> U -> 990 | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS24_TC9 | TC-009462 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals include it) → approved | running_total | 7 -> 990 | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS24_TC10 | TC-009463 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined | response_check | 7 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS25 BUYPASS ATL105 MasterCard Credit Merchandise Return – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS25_TC1 | TC-009464 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Merchandise Return → approved | happy_path | 7 | 1: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS25_TC2 | TC-009465 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 7 -> U | 1: approved (any of 0, 2) (INFER) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS25_TC3 | TC-009466 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 7 -> U | 1: approved (any of 0, 2) (INFER) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS25_TC4 | TC-009467 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS25_TC5 | TC-009468 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 7 -> U -> U | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS25_TC6 | TC-009469 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | running_total | 7 -> U -> 990 | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS25_TC7 | TC-009470 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals include it) → approved | running_total | 7 -> 990 | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS25_TC8 | TC-009471 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined | response_check | 7 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS26 BUYPASS ATL105 MasterCard Credit Merchandise Return – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS26_TC1 | TC-009472 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Merchandise Return → approved | happy_path | 7 | 1: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS26_TC2 | TC-009473 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 7 -> U | 1: approved (any of 0, 2) (INFER) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS26_TC3 | TC-009474 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 7 -> U | 1: approved (any of 0, 2) (INFER) ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS26_TC4 | TC-009475 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS26_TC5 | TC-009476 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 7 -> U -> U | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS26_TC6 | TC-009477 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | running_total | 7 -> U -> 990 | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS26_TC7 | TC-009478 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals include it) → approved | running_total | 7 -> 990 | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS26_TC8 | TC-009479 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined | response_check | 7 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS27 BUYPASS ATL105 MasterCard Credit Merchandise Return – Credential on File (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS27_TC1 | TC-009480 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Merchandise Return → approved | happy_path | 7 | 1: approved (any of 0, 2) (INFER) | pending_sme |
| BR1_TS27_TC2 | TC-009481 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 7 -> U | 1: approved (any of 0, 2) (INFER) ; 2: 1 (FLAG) | pending_sme |
| BR1_TS27_TC3 | TC-009482 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 7 -> U | 1: approved (any of 0, 2) (INFER) ; 2: 1 (FLAG) | pending_sme |
| BR1_TS27_TC4 | TC-009483 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 0, 2) (INFER) | pending_sme |
| BR1_TS27_TC5 | TC-009484 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 7 -> U -> U | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR1_TS27_TC6 | TC-009485 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | running_total | 7 -> U -> 990 | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS27_TC7 | TC-009486 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals include it) → approved | running_total | 7 -> 990 | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS27_TC8 | TC-009487 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined | response_check | 7 | 1: 1 (ASSERT) | pending_sme |

### BR1_TS28 BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS28_TC1 | TC-009488 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved | happy_path | 7 | 1: approved (any of 0, 2) (INFER) | pending_sme |
| BR1_TS28_TC2 | TC-009489 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Sequence Number different from the original → declined (to confirm) | single_rule_broken | 7 -> U | 1: approved (any of 0, 2) (INFER) ; 2: 1 (FLAG) | pending_sme |
| BR1_TS28_TC3 | TC-009490 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return with Terminal Identifier different from the original → declined (to confirm) | single_rule_broken | 7 -> U | 1: approved (any of 0, 2) (INFER) ; 2: 1 (FLAG) | pending_sme |
| BR1_TS28_TC4 | TC-009491 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 0, 2) (INFER) | pending_sme |
| BR1_TS28_TC5 | TC-009492 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 7 -> U -> U | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR1_TS28_TC6 | TC-009493 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals include it) → approved | running_total | 7 -> U -> 990 | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 0, 2) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS28_TC7 | TC-009494 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals include it) → approved | running_total | 7 -> 990 | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS28_TC8 | TC-009495 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined | response_check | 7 | 1: 1 (ASSERT) | pending_sme |

### BR1_TS29 BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS29_TC1 | TC-009719 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry required Standard Message Data Segment omitted → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | ready |
| BR1_TS29_TC2 | TC-009496 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved | happy_path | E | 1: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS29_TC3 | TC-009497 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry, then Totals Request (totals include it) → approved | running_total | E -> 990 | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS29_TC4 | TC-009498 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry on a POS terminal with offline pin → approved | pairwise | E | 1: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS29_TC5 | TC-009499 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS30 BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS30_TC1 | TC-009500 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved | happy_path | E | 1: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS30_TC2 | TC-009501 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry, then Totals Request (totals include it) → approved | running_total | E -> 990 | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS30_TC3 | TC-009502 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry on a POS terminal with offline pin → approved | pairwise | E | 1: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS30_TC4 | TC-009503 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS31 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Magnetic Stripe (spec_implied)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS31_TC1 | TC-009504 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved | happy_path | E | 1: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS31_TC2 | TC-009505 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals include it) → approved | running_total | E -> 990 | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS31_TC3 | TC-009506 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS32 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS32_TC1 | TC-009507 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved | happy_path | E | 1: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS32_TC2 | TC-009508 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals include it) → approved | running_total | E -> 990 | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS32_TC3 | TC-009509 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS33 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS33_TC1 | TC-009510 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved | happy_path | E | 1: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS33_TC2 | TC-009511 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals include it) → approved | running_total | E -> 990 | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS33_TC3 | TC-009512 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS34 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS34_TC1 | TC-009513 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved | happy_path | E | 1: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS34_TC2 | TC-009514 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Balance Inquiry, then Totals Request (totals include it) → approved | running_total | E -> 990 | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | requires_review |
| BR1_TS34_TC3 | TC-009515 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS35 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Credential on File (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS35_TC1 | TC-009516 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Balance Inquiry → approved | happy_path | E | 1: approved (any of 0, 2) (INFER) | pending_sme |
| BR1_TS35_TC2 | TC-009517 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Balance Inquiry, then Totals Request (totals include it) → approved | running_total | E -> 990 | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS35_TC3 | TC-009518 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR1_TS36 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS36_TC1 | TC-009519 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved | happy_path | E | 1: approved (any of 0, 2) (INFER) | pending_sme |
| BR1_TS36_TC2 | TC-009520 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals include it) → approved | running_total | E -> 990 | 1: approved (any of 0, 2) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS36_TC3 | TC-009521 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR1_TS47 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS47_TC1 | TC-009522 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS EMV Contact Chip Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS47_TC2 | TC-009523 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined | response_check | 0 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS48 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS48_TC1 | TC-009524 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS EMV Contactless Chip Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS48_TC2 | TC-009525 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined | response_check | 0 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS49 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS49_TC1 | TC-009526 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Magnetic Stripe Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS49_TC2 | TC-009527 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined | response_check | 0 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS50 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS50_TC1 | TC-009528 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Contactless Magnetic Stripe Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS50_TC2 | TC-009529 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined | response_check | 0 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS51 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS51_TC1 | TC-009530 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Manual / Keyed Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS51_TC2 | TC-009531 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Manual / Keyed Purchase/Capture (card issuer declines) → declined | response_check | 0 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS52 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS52_TC1 | TC-009532 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Chip Fallback Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS52_TC2 | TC-009533 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Chip Fallback Purchase/Capture (card issuer declines) → declined | response_check | 0 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS53 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS53_TC1 | TC-009534 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Contactless Mobile Commerce Device Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS53_TC2 | TC-009535 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined | response_check | 0 | 1: 1 (ASSERT) | pending_sme |

### BR1_TS54 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS54_TC1 | TC-009536 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS EMV Contact Chip Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS54_TC2 | TC-009537 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS EMV Contact Chip Authorization Only (card issuer declines) → declined | response_check | 3 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS55 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS55_TC1 | TC-009538 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS EMV Contactless Chip Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS55_TC2 | TC-009539 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS EMV Contactless Chip Authorization Only (card issuer declines) → declined | response_check | 3 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS56 BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS56_TC1 | TC-009540 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Magnetic Stripe Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS56_TC2 | TC-009541 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Magnetic Stripe Authorization Only (card issuer declines) → declined | response_check | 3 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS57 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS57_TC1 | TC-009542 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Contactless Magnetic Stripe Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS57_TC2 | TC-009543 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined | response_check | 3 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS58 BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS58_TC1 | TC-009544 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Manual / Keyed Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS58_TC2 | TC-009545 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Manual / Keyed Authorization Only (card issuer declines) → declined | response_check | 3 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS59 BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS59_TC1 | TC-009546 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Chip Fallback Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS59_TC2 | TC-009547 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Chip Fallback Authorization Only (card issuer declines) → declined | response_check | 3 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS60 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS60_TC1 | TC-009548 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Contactless Mobile Commerce Device Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR1_TS60_TC2 | TC-009549 | BUYPASS ATL105 MasterCard Credit SAMPLE Hospitality POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined | response_check | 3 | 1: 1 (ASSERT) | pending_sme |

### BR1_TS147 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS147_TC1 | TC-009550 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS147_TC2 | TC-009551 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 0 -> 8 -> 8 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS147_TC3 | TC-009552 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS147_TC4 | TC-009553 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined | response_check | 0 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS148 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS148_TC1 | TC-009554 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS148_TC2 | TC-009555 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 0 -> 8 -> 8 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS148_TC3 | TC-009556 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS148_TC4 | TC-009557 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined | response_check | 0 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS149 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS149_TC1 | TC-009558 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS149_TC2 | TC-009559 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 0 -> 8 -> 8 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS149_TC3 | TC-009560 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined | response_check | 0 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS150 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS150_TC1 | TC-009561 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS150_TC2 | TC-009562 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 0 -> 8 -> 8 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS150_TC3 | TC-009563 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined | response_check | 0 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS151 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS151_TC1 | TC-009564 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Manual / Keyed Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS151_TC2 | TC-009565 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Manual / Keyed Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 0 -> 8 -> 8 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS151_TC3 | TC-009566 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Manual / Keyed Purchase/Capture (card issuer declines) → declined | response_check | 0 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS152 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS152_TC1 | TC-009567 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Chip Fallback Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS152_TC2 | TC-009568 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Chip Fallback Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 0 -> 8 -> 8 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS152_TC3 | TC-009569 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Chip Fallback Purchase/Capture (card issuer declines) → declined | response_check | 0 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS153 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS153_TC1 | TC-009570 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS153_TC2 | TC-009571 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 0 -> 8 -> 8 | 1: 0 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR1_TS153_TC3 | TC-009572 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined | response_check | 0 | 1: 1 (ASSERT) | pending_sme |

### BR1_TS154 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS154_TC1 | TC-009573 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contact Chip Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS154_TC2 | TC-009574 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contact Chip Authorization Only (card issuer declines) → declined | response_check | 3 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS155 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS155_TC1 | TC-009575 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contactless Chip Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS155_TC2 | TC-009576 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contactless Chip Authorization Only (card issuer declines) → declined | response_check | 3 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS156 BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS156_TC1 | TC-009577 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Magnetic Stripe Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS156_TC2 | TC-009578 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Magnetic Stripe Authorization Only (card issuer declines) → declined | response_check | 3 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS157 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS157_TC1 | TC-009579 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Contactless Magnetic Stripe Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS157_TC2 | TC-009580 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined | response_check | 3 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS158 BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS158_TC1 | TC-009581 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Manual / Keyed Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS158_TC2 | TC-009582 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Manual / Keyed Authorization Only (card issuer declines) → declined | response_check | 3 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS159 BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS159_TC1 | TC-009583 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Chip Fallback Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS159_TC2 | TC-009584 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Chip Fallback Authorization Only (card issuer declines) → declined | response_check | 3 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS160 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS160_TC1 | TC-009585 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Contactless Mobile Commerce Device Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR1_TS160_TC2 | TC-009586 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined | response_check | 3 | 1: 1 (ASSERT) | pending_sme |

### BR1_TS161 BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS161_TC1 | TC-009587 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contact Chip Merchandise Return → approved | happy_path | 7 | 1: approved (any of 0, 2) (INFER) | needs_client_input |

### BR1_TS162 BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS162_TC1 | TC-009588 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contactless Chip Merchandise Return → approved | happy_path | 7 | 1: approved (any of 0, 2) (INFER) | needs_client_input |

### BR1_TS163 BUYPASS ATL105 MasterCard Credit Merchandise Return – Magnetic Stripe (spec_implied)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS163_TC1 | TC-009589 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Magnetic Stripe Merchandise Return → approved | happy_path | 7 | 1: approved (any of 0, 2) (INFER) | needs_client_input |

### BR1_TS164 BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS164_TC1 | TC-009590 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Contactless Magnetic Stripe Merchandise Return → approved | happy_path | 7 | 1: approved (any of 0, 2) (INFER) | needs_client_input |

### BR1_TS165 BUYPASS ATL105 MasterCard Credit Merchandise Return – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS165_TC1 | TC-009591 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Manual / Keyed Merchandise Return → approved | happy_path | 7 | 1: approved (any of 0, 2) (INFER) | needs_client_input |

### BR1_TS166 BUYPASS ATL105 MasterCard Credit Merchandise Return – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS166_TC1 | TC-009592 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Chip Fallback Merchandise Return → approved | happy_path | 7 | 1: approved (any of 0, 2) (INFER) | needs_client_input |

### BR1_TS167 BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS167_TC1 | TC-009593 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS Contactless Mobile Commerce Device Merchandise Return → approved | happy_path | 7 | 1: approved (any of 0, 2) (INFER) | pending_sme |

### BR1_TS168 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS168_TC1 | TC-009722 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture Product Amount contains a character outside its character type (N) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | needs_client_input |
| BR1_TS168_TC2 | TC-009594 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture → approved | happy_path | 4 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS168_TC3 | TC-009595 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS168_TC4 | TC-009596 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 4 -> Z -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS168_TC5 | TC-009597 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) | invalid_transition | 4 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS168_TC6 | TC-009598 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved | response_check | 4 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS168_TC7 | TC-009599 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture (card issuer declines) → declined | response_check | 4 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS169 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS169_TC1 | TC-009600 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture → approved | happy_path | 4 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS169_TC2 | TC-009601 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS169_TC3 | TC-009602 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 4 -> Z -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS169_TC4 | TC-009603 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) | invalid_transition | 4 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS169_TC5 | TC-009604 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved | response_check | 4 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS169_TC6 | TC-009605 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture (card issuer declines) → declined | response_check | 4 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS170 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS170_TC1 | TC-009606 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture → approved | happy_path | 4 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS170_TC2 | TC-009607 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS170_TC3 | TC-009608 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 4 -> Z -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS170_TC4 | TC-009609 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) | invalid_transition | 4 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS170_TC5 | TC-009610 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture (card issuer declines) → declined | response_check | 4 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS171 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS171_TC1 | TC-009611 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture → approved | happy_path | 4 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS171_TC2 | TC-009612 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS171_TC3 | TC-009613 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 4 -> Z -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS171_TC4 | TC-009614 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) | invalid_transition | 4 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS171_TC5 | TC-009615 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined | response_check | 4 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS172 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS172_TC1 | TC-009616 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture → approved | happy_path | 4 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS172_TC2 | TC-009617 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | pending_sme |
| BR1_TS172_TC3 | TC-009618 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 4 -> Z -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR1_TS172_TC4 | TC-009619 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) | invalid_transition | 4 -> Z | 1: no response expected ; 2: 1 (FLAG) | pending_sme |
| BR1_TS172_TC5 | TC-009620 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined | response_check | 4 | 1: 1 (ASSERT) | pending_sme |

### BR1_TS173 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS173_TC1 | TC-009726 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only Encrypted PIN Block Data one byte over its documented maximum length (36) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | needs_client_input |
| BR1_TS173_TC2 | TC-009621 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only → approved | happy_path | 5 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS173_TC3 | TC-009622 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Cancellation → approved | valid_flow | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS173_TC4 | TC-009623 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS173_TC5 | TC-009624 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved | valid_flow | 5 -> 4 -> Z | 1: 2 (ASSERT) ; 2: no response expected ; 3: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS173_TC6 | TC-009625 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #1] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS173_TC7 | TC-009626 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #1] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS173_TC8 | TC-009627 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 5 -> S | 1: F (FLAG) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS173_TC9 | TC-009628 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 5 -> 5 | 1: F (FLAG) ; 2: 2 (ASSERT) | needs_client_input |
| BR1_TS173_TC10 | TC-009629 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #2] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS173_TC11 | TC-009630 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #2] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS173_TC12 | TC-009631 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 5 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS173_TC13 | TC-009632 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only (card issuer declines) → declined | response_check | 5 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS174 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS174_TC1 | TC-009724 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only Required field Prompt Code sent empty → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | needs_client_input |
| BR1_TS174_TC2 | TC-009633 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only → approved | happy_path | 5 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS174_TC3 | TC-009634 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Cancellation → approved | valid_flow | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS174_TC4 | TC-009635 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS174_TC5 | TC-009636 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved | valid_flow | 5 -> 4 -> Z | 1: 2 (ASSERT) ; 2: no response expected ; 3: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS174_TC6 | TC-009637 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #1] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS174_TC7 | TC-009638 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #1] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS174_TC8 | TC-009639 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 5 -> S | 1: F (FLAG) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS174_TC9 | TC-009640 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 5 -> 5 | 1: F (FLAG) ; 2: 2 (ASSERT) | needs_client_input |
| BR1_TS174_TC10 | TC-009641 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #2] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS174_TC11 | TC-009642 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #2] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS174_TC12 | TC-009643 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 5 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS174_TC13 | TC-009644 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only (card issuer declines) → declined | response_check | 5 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS175 BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS175_TC1 | TC-009723 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only Required field Prompt Code omitted → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | needs_client_input |
| BR1_TS175_TC2 | TC-009645 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Cancellation (Cancellation with Transaction Link Identifier) → approved | happy_path | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS175_TC3 | TC-009646 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture (Purchase/Capture with Transaction Link Identifier) → approved | happy_path | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS175_TC4 | TC-009647 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Cancellation (Cancellation with Universal Unique Identifier) → approved | happy_path | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS175_TC5 | TC-009648 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture (Purchase/Capture with Universal Unique Identifier) → approved | happy_path | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS175_TC6 | TC-009649 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only → approved | happy_path | 5 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS175_TC7 | TC-009650 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS175_TC8 | TC-009651 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS175_TC9 | TC-009652 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved | valid_flow | 5 -> 4 -> Z | 1: 2 (ASSERT) ; 2: no response expected ; 3: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS175_TC10 | TC-009653 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS175_TC11 | TC-009654 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS175_TC12 | TC-009655 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 5 -> S | 1: F (FLAG) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS175_TC13 | TC-009656 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 5 -> 5 | 1: F (FLAG) ; 2: 2 (ASSERT) | needs_client_input |
| BR1_TS175_TC14 | TC-009657 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 5 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS175_TC15 | TC-009658 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only (card issuer declines) → declined | response_check | 5 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS176 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS176_TC1 | TC-009659 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only → approved | happy_path | 5 | 1: 2 (ASSERT) | needs_client_input |
| BR1_TS176_TC2 | TC-009660 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS176_TC3 | TC-009661 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS176_TC4 | TC-009662 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved | valid_flow | 5 -> 4 -> Z | 1: 2 (ASSERT) ; 2: no response expected ; 3: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS176_TC5 | TC-009663 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS176_TC6 | TC-009664 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | needs_client_input |
| BR1_TS176_TC7 | TC-009665 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 5 -> S | 1: F (FLAG) ; 2: approved (any of 0, 2) (INFER) | needs_client_input |
| BR1_TS176_TC8 | TC-009666 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 5 -> 5 | 1: F (FLAG) ; 2: 2 (ASSERT) | needs_client_input |
| BR1_TS176_TC9 | TC-009667 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 5 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS176_TC10 | TC-009668 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined | response_check | 5 | 1: 1 (ASSERT) | needs_client_input |

### BR1_TS177 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS177_TC1 | TC-009669 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only → approved | happy_path | 5 | 1: 2 (ASSERT) | pending_sme |
| BR1_TS177_TC2 | TC-009670 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved | valid_flow | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) | pending_sme |
| BR1_TS177_TC3 | TC-009671 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS177_TC4 | TC-009672 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved | valid_flow | 5 -> 4 -> Z | 1: 2 (ASSERT) ; 2: no response expected ; 3: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | pending_sme |
| BR1_TS177_TC5 | TC-009673 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS177_TC6 | TC-009674 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS177_TC7 | TC-009675 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 5 -> S | 1: F (FLAG) ; 2: approved (any of 0, 2) (INFER) | pending_sme |
| BR1_TS177_TC8 | TC-009676 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 5 -> 5 | 1: F (FLAG) ; 2: 2 (ASSERT) | pending_sme |
| BR1_TS177_TC9 | TC-009677 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 5 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0, 2) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR1_TS177_TC10 | TC-009678 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined | response_check | 5 | 1: 1 (ASSERT) | pending_sme |

### BR1_TS178 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS178_TC1 | TC-009679 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT EMV Contact Chip Purchase/Capture → approved | happy_path | 4 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS178_TC2 | TC-009680 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT EMV Contact Chip Purchase/Capture with Final Amount Indicator → approved | happy_path | 4 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS178_TC3 | TC-009681 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS178_TC4 | TC-009682 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 4 -> Z -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS178_TC5 | TC-009683 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT EMV Contact Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) | invalid_transition | 4 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS178_TC6 | TC-009684 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT EMV Contact Chip Purchase/Capture on a CAT terminal with offline pin → approved | pairwise | 4 | 1: 0 (ASSERT) | needs_client_input |

### BR1_TS179 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS179_TC1 | TC-009685 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT EMV Contactless Chip Purchase/Capture → approved | happy_path | 4 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS179_TC2 | TC-009686 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT EMV Contactless Chip Purchase/Capture with Final Amount Indicator → approved | happy_path | 4 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS179_TC3 | TC-009687 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS179_TC4 | TC-009688 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 4 -> Z -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS179_TC5 | TC-009689 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT EMV Contactless Chip Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) | invalid_transition | 4 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |
| BR1_TS179_TC6 | TC-009690 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT EMV Contactless Chip Purchase/Capture on a CAT terminal with offline pin → approved | pairwise | 4 | 1: 0 (ASSERT) | needs_client_input |

### BR1_TS180 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS180_TC1 | TC-009691 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT Magnetic Stripe Purchase/Capture → approved | happy_path | 4 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS180_TC2 | TC-009692 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS180_TC3 | TC-009693 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 4 -> Z -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS180_TC4 | TC-009694 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) | invalid_transition | 4 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |

### BR1_TS181 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS181_TC1 | TC-009695 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT Contactless Magnetic Stripe Purchase/Capture → approved | happy_path | 4 | 1: 0 (ASSERT) | needs_client_input |
| BR1_TS181_TC2 | TC-009696 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | needs_client_input |
| BR1_TS181_TC3 | TC-009697 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 4 -> Z -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) ; 3: 1 (FLAG) | needs_client_input |
| BR1_TS181_TC4 | TC-009698 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT Contactless Magnetic Stripe Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) | invalid_transition | 4 -> Z | 1: no response expected ; 2: 1 (FLAG) | needs_client_input |

### BR1_TS182 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS182_TC1 | TC-009699 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT Contactless Mobile Commerce Device Purchase/Capture → approved | happy_path | 4 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS182_TC2 | TC-009700 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) | pending_sme |
| BR1_TS182_TC3 | TC-009701 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 4 -> Z -> Z | 1: no response expected ; 2: answered (any of 0, 2, 3, 4, 5, 6, 7, 8, 9, B, C, D, E, F, G, H, J, K, L, N, O, S, T, U, V, W, X, Y) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR1_TS182_TC4 | TC-009702 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT Contactless Mobile Commerce Device Purchase/Capture (lost_before_host), then Time-out Reversal (the original never reached the host) → declined (to confirm) | invalid_transition | 4 -> Z | 1: no response expected ; 2: 1 (FLAG) | pending_sme |

### BR1_TS183 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS183_TC1 | TC-009703 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6051 POS EMV Contact Chip Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |

### BR1_TS184 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS184_TC1 | TC-009704 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6051 POS EMV Contactless Chip Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |

### BR1_TS185 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS185_TC1 | TC-009705 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6051 POS Magnetic Stripe Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |

### BR1_TS186 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS186_TC1 | TC-009706 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6051 POS Contactless Magnetic Stripe Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |

### BR1_TS187 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS187_TC1 | TC-009707 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6051 POS Manual / Keyed Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |

### BR1_TS188 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS188_TC1 | TC-009708 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6051 POS Chip Fallback Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |

### BR1_TS189 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS189_TC1 | TC-009709 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6051 POS Contactless Mobile Commerce Device Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |

### BR1_TS190 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS190_TC1 | TC-009710 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6211 POS EMV Contact Chip Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |

### BR1_TS191 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS191_TC1 | TC-009711 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6211 POS EMV Contactless Chip Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |

### BR1_TS192 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS192_TC1 | TC-009712 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6211 POS Magnetic Stripe Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |

### BR1_TS193 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS193_TC1 | TC-009713 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6211 POS Contactless Magnetic Stripe Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |

### BR1_TS194 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS194_TC1 | TC-009714 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6211 POS Manual / Keyed Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |

### BR1_TS195 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS195_TC1 | TC-009715 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6211 POS Chip Fallback Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | needs_client_input |

### BR1_TS196 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS196_TC1 | TC-009716 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 6211 POS Contactless Mobile Commerce Device Purchase/Capture → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |

## Scenarios without test cases

- BR1_TS37 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip
- BR1_TS38 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip
- BR1_TS39 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe
- BR1_TS40 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe
- BR1_TS41 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR1_TS42 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip
- BR1_TS43 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip
- BR1_TS44 BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe
- BR1_TS45 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe
- BR1_TS46 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device
- BR1_TS61 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip
- BR1_TS62 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip
- BR1_TS63 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe
- BR1_TS64 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe
- BR1_TS65 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR1_TS66 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip
- BR1_TS67 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip
- BR1_TS68 BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe
- BR1_TS69 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe
- BR1_TS70 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device
- BR1_TS71 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip
- BR1_TS72 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip
- BR1_TS73 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe
- BR1_TS74 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe
- BR1_TS75 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed
- BR1_TS76 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback
- BR1_TS77 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR1_TS78 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip
- BR1_TS79 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip
- BR1_TS80 BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe
- BR1_TS81 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe
- BR1_TS82 BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed
- BR1_TS83 BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback
- BR1_TS84 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device
- BR1_TS85 BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip
- BR1_TS86 BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip
- BR1_TS87 BUYPASS ATL105 MasterCard Credit Merchandise Return – Magnetic Stripe
- BR1_TS88 BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Magnetic Stripe
- BR1_TS89 BUYPASS ATL105 MasterCard Credit Merchandise Return – Manual / Keyed
- BR1_TS90 BUYPASS ATL105 MasterCard Credit Merchandise Return – Chip Fallback
- BR1_TS91 BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Mobile Commerce Device
- BR1_TS92 BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contact Chip
- BR1_TS93 BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contactless Chip
- BR1_TS94 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Magnetic Stripe
- BR1_TS95 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Magnetic Stripe
- BR1_TS96 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Manual / Keyed
- BR1_TS97 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Chip Fallback
- BR1_TS98 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Mobile Commerce Device
- BR1_TS99 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip
- BR1_TS100 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip
- BR1_TS101 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe
- BR1_TS102 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe
- BR1_TS103 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR1_TS104 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip
- BR1_TS105 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip
- BR1_TS106 BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe
- BR1_TS107 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe
- BR1_TS108 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device
- BR1_TS109 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip
- BR1_TS110 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip
- BR1_TS111 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe
- BR1_TS112 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe
- BR1_TS113 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed
- BR1_TS114 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback
- BR1_TS115 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR1_TS116 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip
- BR1_TS117 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip
- BR1_TS118 BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe
- BR1_TS119 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe
- BR1_TS120 BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed
- BR1_TS121 BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback
- BR1_TS122 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device
- BR1_TS123 BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip
- BR1_TS124 BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip
- BR1_TS125 BUYPASS ATL105 MasterCard Credit Merchandise Return – Magnetic Stripe
- BR1_TS126 BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Magnetic Stripe
- BR1_TS127 BUYPASS ATL105 MasterCard Credit Merchandise Return – Manual / Keyed
- BR1_TS128 BUYPASS ATL105 MasterCard Credit Merchandise Return – Chip Fallback
- BR1_TS129 BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Mobile Commerce Device
- BR1_TS130 BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contact Chip
- BR1_TS131 BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contactless Chip
- BR1_TS132 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Magnetic Stripe
- BR1_TS133 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Magnetic Stripe
- BR1_TS134 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Manual / Keyed
- BR1_TS135 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Chip Fallback
- BR1_TS136 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Mobile Commerce Device
- BR1_TS137 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip
- BR1_TS138 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip
- BR1_TS139 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe
- BR1_TS140 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe
- BR1_TS141 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR1_TS142 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip
- BR1_TS143 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip
- BR1_TS144 BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe
- BR1_TS145 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe
- BR1_TS146 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device

## Planned but not generated

- BR1_TS168 G-VF-35e1056df6: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS168 G-IT-90581148ed: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS169 G-VF-35e1056df6: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS169 G-IT-90581148ed: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS170 G-HP-aa31ed0fb6: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS170 G-HP-22d1e41da1: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS170 G-VF-35e1056df6: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS170 G-IT-90581148ed: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS171 G-VF-35e1056df6: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS171 G-IT-90581148ed: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS172 G-VF-35e1056df6: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS172 G-IT-90581148ed: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS173 G-VF-503fd2a5c7: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS174 G-VF-503fd2a5c7: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS175 G-VF-503fd2a5c7: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS176 G-VF-503fd2a5c7: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS177 G-VF-503fd2a5c7: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR1_TS178 G-VF-35e1056df6: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR1_TS179 G-VF-35e1056df6: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR1_TS180 G-HP-aa31ed0fb6: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR1_TS180 G-HP-22d1e41da1: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR1_TS180 G-VF-35e1056df6: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR1_TS181 G-VF-35e1056df6: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR1_TS182 G-VF-35e1056df6: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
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
- BR1_TS71 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS72 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS73 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS74 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS75 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS76 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS77 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS78 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS79 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS80 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS81 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS82 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS83 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS84 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS85 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS86 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS87 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS88 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS89 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS90 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS91 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS92 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS93 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS94 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS95 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS96 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS97 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS98 : deferred_pending_sme: context SUPERMARKET-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS99 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS100 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS101 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS102 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS103 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS104 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS105 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS106 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS107 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS108 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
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
- BR1_TS130 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS131 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS132 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS133 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS134 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS135 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS136 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS137 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS138 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS139 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS140 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS141 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS142 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS143 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS144 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS145 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS146 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

34 of 34 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.
