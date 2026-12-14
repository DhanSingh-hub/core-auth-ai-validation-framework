# Test cases - BR95 BUYPASS ATL105 Unocal Corporation Proprietary

Build `full-atl105-2c05fe0bac`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 155 |
| Test cases | 340 |
| By status | pending_sme: 340 |
| By polarity | Positive: 297, Negative: 43 |
| Verification | PASS: 340 |
| Verification level | PASS: 318, PASS_WITH_ADVISORIES: 22 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 260, ASSERT: 59, INFER: 21 |
| Scenarios with test cases | 29 / 155 |
| Validation | 23 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 93 |
| decision_table Decision table | 27 |
| valid_flow Valid flow | 84 |
| fault_recovery Fault / recovery | 9 |
| idempotency_retry Idempotency / duplicate / retry | 7 |
| running_total Running total / state | 59 |
| response_check Response / oracle check | 43 |
| pairwise Interaction (pairwise) | 4 |
| single_rule_broken Single rule broken | 14 |

## BR95 BUYPASS ATL105 Unocal Corporation Proprietary


### BR95_TS1 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS1_TC1 | TC-025796 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined | single_rule_broken | EMV Financial Transaction Request | 1 (FLAG) | pending_sme |
| BR95_TS1_TC2 | TC-025391 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR95_TS1_TC3 | TC-025392 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) [Card Type 056] | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR95_TS1_TC4 | TC-025394 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR95_TS1_TC5 | TC-025395 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR95_TS1_TC6 | TC-025396 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR95_TS1_TC7 | TC-025398 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR95_TS1_TC8 | TC-025399 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR95_TS1_TC9 | TC-025403 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR95_TS1_TC10 | TC-025404 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR95_TS1_TC11 | TC-025405 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR95_TS1_TC12 | TC-025406 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides | decision_table | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR95_TS1_TC13 | TC-025408 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR95_TS1_TC14 | TC-025409 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR95_TS1_TC15 | TC-025410 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR95_TS1_TC16 | TC-025411 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR95_TS1_TC17 | TC-025412 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR95_TS1_TC18 | TC-025413 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR95_TS1_TC19 | TC-025414 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR95_TS1_TC20 | TC-025415 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR95_TS1_TC21 | TC-025416 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR95_TS1_TC22 | TC-025417 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR95_TS1_TC23 | TC-025421 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR95_TS1_TC24 | TC-025423 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR95_TS2 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS2_TC1 | TC-025795 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Terminal Identifier one byte over its documented maximum length (22) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR95_TS2_TC2 | TC-025424 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR95_TS2_TC3 | TC-025425 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) [Card Type 056] | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR95_TS2_TC4 | TC-025427 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR95_TS2_TC5 | TC-025428 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR95_TS2_TC6 | TC-025429 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR95_TS2_TC7 | TC-025431 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR95_TS2_TC8 | TC-025432 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR95_TS2_TC9 | TC-025436 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR95_TS2_TC10 | TC-025437 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR95_TS2_TC11 | TC-025438 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR95_TS2_TC12 | TC-025440 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR95_TS2_TC13 | TC-025441 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR95_TS2_TC14 | TC-025442 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR95_TS2_TC15 | TC-025443 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR95_TS2_TC16 | TC-025444 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR95_TS2_TC17 | TC-025445 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR95_TS2_TC18 | TC-025446 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR95_TS2_TC19 | TC-025447 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR95_TS2_TC20 | TC-025448 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR95_TS2_TC21 | TC-025449 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR95_TS2_TC22 | TC-025453 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR95_TS2_TC23 | TC-025455 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR95_TS3 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS3_TC1 | TC-025456 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR95_TS3_TC2 | TC-025457 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 056] | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR95_TS3_TC3 | TC-025459 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR95_TS3_TC4 | TC-025460 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR95_TS3_TC5 | TC-025461 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR95_TS3_TC6 | TC-025463 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR95_TS3_TC7 | TC-025464 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR95_TS3_TC8 | TC-025468 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR95_TS3_TC9 | TC-025469 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR95_TS3_TC10 | TC-025470 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR95_TS3_TC11 | TC-025471 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR95_TS3_TC12 | TC-025472 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR95_TS3_TC13 | TC-025473 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | pending_sme |
| BR95_TS3_TC14 | TC-025474 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR95_TS3_TC15 | TC-025475 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR95_TS3_TC16 | TC-025476 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR95_TS3_TC17 | TC-025477 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR95_TS3_TC18 | TC-025478 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR95_TS3_TC19 | TC-025479 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR95_TS3_TC20 | TC-025480 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR95_TS3_TC21 | TC-025481 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR95_TS3_TC22 | TC-025482 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR95_TS3_TC23 | TC-025483 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR95_TS3_TC24 | TC-025487 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR95_TS3_TC25 | TC-025489 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR95_TS3_TC26 | TC-025490 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME | happy_path | S | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS3_TC27 | TC-025491 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR95_TS4 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS4_TC1 | TC-025492 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS4_TC2 | TC-025493 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS4_TC3 | TC-025495 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS4_TC4 | TC-025496 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS4_TC5 | TC-025497 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS4_TC6 | TC-025499 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS4_TC7 | TC-025500 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS4_TC8 | TC-025504 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS4_TC9 | TC-025505 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS4_TC10 | TC-025506 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS4_TC11 | TC-025507 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS4_TC12 | TC-025508 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS4_TC13 | TC-025509 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS4_TC14 | TC-025510 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS4_TC15 | TC-025511 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS4_TC16 | TC-025512 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS4_TC17 | TC-025513 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR95_TS4_TC18 | TC-025514 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS4_TC19 | TC-025515 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS4_TC20 | TC-025516 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS4_TC21 | TC-025519 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS4_TC22 | TC-025520 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS4_TC23 | TC-025522 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR95_TS5 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS5_TC1 | TC-025523 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS5_TC2 | TC-025524 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS5_TC3 | TC-025526 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS5_TC4 | TC-025527 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS5_TC5 | TC-025528 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS5_TC6 | TC-025530 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS5_TC7 | TC-025531 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS5_TC8 | TC-025535 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS5_TC9 | TC-025536 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS5_TC10 | TC-025537 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS5_TC11 | TC-025538 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS5_TC12 | TC-025539 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS5_TC13 | TC-025540 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS5_TC14 | TC-025541 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS5_TC15 | TC-025542 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS5_TC16 | TC-025543 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS5_TC17 | TC-025544 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS5_TC18 | TC-025545 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR95_TS5_TC19 | TC-025546 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS5_TC20 | TC-025547 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS5_TC21 | TC-025548 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS5_TC22 | TC-025551 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS5_TC23 | TC-025552 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS5_TC24 | TC-025554 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR95_TS6 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS6_TC1 | TC-025555 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS6_TC2 | TC-025556 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS6_TC3 | TC-025558 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS6_TC4 | TC-025559 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS6_TC5 | TC-025560 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS6_TC6 | TC-025562 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS6_TC7 | TC-025563 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS6_TC8 | TC-025567 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS6_TC9 | TC-025568 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS6_TC10 | TC-025569 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS6_TC11 | TC-025570 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS6_TC12 | TC-025571 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS6_TC13 | TC-025572 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS6_TC14 | TC-025573 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS6_TC15 | TC-025574 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS6_TC16 | TC-025575 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS6_TC17 | TC-025576 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR95_TS6_TC18 | TC-025577 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS6_TC19 | TC-025578 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS6_TC20 | TC-025579 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS6_TC21 | TC-025582 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS6_TC22 | TC-025583 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS6_TC23 | TC-025585 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR95_TS7 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS7_TC1 | TC-025586 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS7_TC2 | TC-025587 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS7_TC3 | TC-025589 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS7_TC4 | TC-025590 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS7_TC5 | TC-025591 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS7_TC6 | TC-025593 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS7_TC7 | TC-025594 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS7_TC8 | TC-025598 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS7_TC9 | TC-025599 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS7_TC10 | TC-025600 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS7_TC11 | TC-025601 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS7_TC12 | TC-025602 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS7_TC13 | TC-025603 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS7_TC14 | TC-025604 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS7_TC15 | TC-025605 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS7_TC16 | TC-025606 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS7_TC17 | TC-025607 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS7_TC18 | TC-025608 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR95_TS7_TC19 | TC-025609 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS7_TC20 | TC-025610 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS7_TC21 | TC-025611 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS7_TC22 | TC-025614 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS7_TC23 | TC-025615 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS7_TC24 | TC-025617 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR95_TS8 BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Purchase – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS8_TC1 | TC-025618 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase → approved (to confirm) (support to confirm) | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS8_TC2 | TC-025619 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS8_TC3 | TC-025620 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal → approved (support to confirm) | valid_flow | 6 -> C | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS8_TC4 | TC-025621 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Time-out Reversal → approved (support to confirm) | valid_flow | 6 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS8_TC5 | TC-025622 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 6 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS8_TC6 | TC-025623 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal, then Mail/Phone Purchase (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 6 -> Z -> 6 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS8_TC7 | TC-025624 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 6 -> C -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS8_TC8 | TC-025625 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 6 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS8_TC9 | TC-025626 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 6 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS8_TC10 | TC-025627 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS8_TC11 | TC-025628 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) (support to confirm) | response_check | 6 | 1: not stated by the spec (FLAG) | pending_sme |

### BR95_TS9 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contact Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS9_TC1 | TC-025629 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR95_TS9_TC2 | TC-025630 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) [Card Type 056] | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR95_TS9_TC3 | TC-025631 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR95_TS9_TC4 | TC-025632 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR95_TS9_TC5 | TC-025633 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR95_TS9_TC6 | TC-025634 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR95_TS9_TC7 | TC-025635 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR95_TS9_TC8 | TC-025636 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR95_TS9_TC9 | TC-025637 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR95_TS9_TC10 | TC-025638 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR95_TS9_TC11 | TC-025639 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR95_TS9_TC12 | TC-025640 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved | pairwise | 3 | 1: 2 (ASSERT) | pending_sme |
| BR95_TS9_TC13 | TC-025641 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR95_TS10 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contactless Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS10_TC1 | TC-025643 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR95_TS10_TC2 | TC-025644 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) [Card Type 056] | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR95_TS10_TC3 | TC-025645 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR95_TS10_TC4 | TC-025646 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR95_TS10_TC5 | TC-025647 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR95_TS10_TC6 | TC-025648 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR95_TS10_TC7 | TC-025649 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR95_TS10_TC8 | TC-025650 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR95_TS10_TC9 | TC-025651 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR95_TS10_TC10 | TC-025652 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR95_TS10_TC11 | TC-025653 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR95_TS10_TC12 | TC-025654 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved | pairwise | 3 | 1: 2 (ASSERT) | pending_sme |
| BR95_TS10_TC13 | TC-025655 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR95_TS11 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS11_TC1 | TC-025657 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR95_TS11_TC2 | TC-025658 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 056] | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR95_TS11_TC3 | TC-025659 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR95_TS11_TC4 | TC-025660 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR95_TS11_TC5 | TC-025661 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR95_TS11_TC6 | TC-025662 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR95_TS11_TC7 | TC-025663 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR95_TS11_TC8 | TC-025664 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR95_TS11_TC9 | TC-025665 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR95_TS11_TC10 | TC-025666 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR95_TS12 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS12_TC1 | TC-025668 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS12_TC2 | TC-025669 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS12_TC3 | TC-025670 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS12_TC4 | TC-025671 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS12_TC5 | TC-025672 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS12_TC6 | TC-025673 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS12_TC7 | TC-025674 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS12_TC8 | TC-025675 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS12_TC9 | TC-025676 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS12_TC10 | TC-025677 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS12_TC11 | TC-025678 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR95_TS13 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS13_TC1 | TC-025679 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS13_TC2 | TC-025680 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS13_TC3 | TC-025681 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS13_TC4 | TC-025682 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS13_TC5 | TC-025683 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS13_TC6 | TC-025684 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS13_TC7 | TC-025685 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS13_TC8 | TC-025686 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS13_TC9 | TC-025687 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS13_TC10 | TC-025688 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS13_TC11 | TC-025689 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR95_TS14 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS14_TC1 | TC-025690 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS14_TC2 | TC-025691 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS14_TC3 | TC-025692 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS14_TC4 | TC-025693 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS14_TC5 | TC-025694 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS14_TC6 | TC-025695 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS14_TC7 | TC-025696 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS14_TC8 | TC-025697 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS14_TC9 | TC-025698 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS14_TC10 | TC-025699 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS14_TC11 | TC-025700 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR95_TS15 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS15_TC1 | TC-025701 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS15_TC2 | TC-025702 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS15_TC3 | TC-025703 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS15_TC4 | TC-025704 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS15_TC5 | TC-025705 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS15_TC6 | TC-025706 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS15_TC7 | TC-025707 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS15_TC8 | TC-025708 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS15_TC9 | TC-025709 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS15_TC10 | TC-025710 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS15_TC11 | TC-025711 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR95_TS16 BUYPASS ATL105 Unocal Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS16_TC1 | TC-025712 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only → approved (to confirm) (support to confirm) | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS16_TC2 | TC-025713 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS16_TC3 | TC-025714 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase → approved (support to confirm) | valid_flow | B -> 6 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS16_TC4 | TC-025715 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | B -> 6 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS16_TC5 | TC-025716 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | B -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS16_TC6 | TC-025717 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase (card issuer declines) → declined (support to confirm) | response_check | B -> 6 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS16_TC7 | TC-025718 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS16_TC8 | TC-025719 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) (support to confirm) | response_check | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS16_TC9 | TC-025720 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) (support to confirm) | single_rule_broken | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS16_TC10 | TC-025721 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) (support to confirm) | single_rule_broken | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS16_TC11 | TC-025722 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 02 (Magnetic Stripe, not supported) → declined (to confirm) (support to confirm) | single_rule_broken | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS16_TC12 | TC-025723 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 91 (Contactless Magnetic Stripe, not supported) → declined (to confirm) (support to confirm) | single_rule_broken | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS16_TC13 | TC-025724 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 79 (Chip Fallback, not supported) → declined (to confirm) (support to confirm) | single_rule_broken | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS16_TC14 | TC-025725 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 82 (Contactless Mobile Commerce Device, not supported) → declined (to confirm) (support to confirm) | single_rule_broken | B | 1: not stated by the spec (FLAG) | pending_sme |

### BR95_TS17 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contact Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS17_TC1 | TC-025793 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field Account Number omitted → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR95_TS17_TC2 | TC-025797 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Merchandise Return Approval Number contains a character outside its character type (AN) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR95_TS17_TC3 | TC-025794 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Merchandise Return EMV Card Sequence Number value not in its documented valid values → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR95_TS17_TC4 | TC-025726 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR95_TS17_TC5 | TC-025727 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) [Card Type 056] | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR95_TS17_TC6 | TC-025728 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR95_TS17_TC7 | TC-025729 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR95_TS17_TC8 | TC-025730 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR95_TS17_TC9 | TC-025731 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm) | pairwise | 7 | 1: 0 (FLAG) | pending_sme |

### BR95_TS18 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contactless Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS18_TC1 | TC-025733 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR95_TS18_TC2 | TC-025734 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) [Card Type 056] | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR95_TS18_TC3 | TC-025735 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR95_TS18_TC4 | TC-025736 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR95_TS18_TC5 | TC-025737 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR95_TS18_TC6 | TC-025738 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm) | pairwise | 7 | 1: 0 (FLAG) | pending_sme |

### BR95_TS19 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS19_TC1 | TC-025740 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR95_TS19_TC2 | TC-025741 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 056] | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR95_TS19_TC3 | TC-025742 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR95_TS19_TC4 | TC-025743 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR95_TS19_TC5 | TC-025744 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR95_TS20 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS20_TC1 | TC-025746 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS20_TC2 | TC-025747 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS20_TC3 | TC-025748 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS20_TC4 | TC-025749 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS20_TC5 | TC-025750 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS20_TC6 | TC-025751 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR95_TS21 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS21_TC1 | TC-025752 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS21_TC2 | TC-025753 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS21_TC3 | TC-025754 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS21_TC4 | TC-025755 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS21_TC5 | TC-025756 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS21_TC6 | TC-025757 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR95_TS22 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS22_TC1 | TC-025758 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS22_TC2 | TC-025759 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS22_TC3 | TC-025760 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS22_TC4 | TC-025761 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS22_TC5 | TC-025762 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS22_TC6 | TC-025763 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR95_TS23 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS23_TC1 | TC-025764 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS23_TC2 | TC-025765 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS23_TC3 | TC-025766 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS23_TC4 | TC-025767 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR95_TS23_TC5 | TC-025768 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS23_TC6 | TC-025769 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR95_TS24 BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS24_TC1 | TC-025770 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Account Verification → approved (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS24_TC2 | TC-025771 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Account Verification → approved [Card Type 056] (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS24_TC3 | TC-025772 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | A -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS24_TC4 | TC-025773 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Account Verification (card issuer declines) → declined (support to confirm) | response_check | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS24_TC5 | TC-025774 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Account Verification sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) (support to confirm) | single_rule_broken | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS24_TC6 | TC-025775 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Magnetic Stripe Account Verification sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) (support to confirm) | single_rule_broken | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR95_TS25 BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS25_TC1 | TC-025776 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Account Verification → approved (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS25_TC2 | TC-025777 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Account Verification → approved [Card Type 056] (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS25_TC3 | TC-025778 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | A -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS25_TC4 | TC-025779 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Account Verification (card issuer declines) → declined (support to confirm) | response_check | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR95_TS26 BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS26_TC1 | TC-025780 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Account Verification → approved (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS26_TC2 | TC-025781 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Account Verification → approved [Card Type 056] (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS26_TC3 | TC-025782 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | A -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS26_TC4 | TC-025783 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Manual / Keyed Account Verification (card issuer declines) → declined (support to confirm) | response_check | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR95_TS27 BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS27_TC1 | TC-025784 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Account Verification → approved (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS27_TC2 | TC-025785 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Account Verification → approved [Card Type 056] (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS27_TC3 | TC-025786 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | A -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS27_TC4 | TC-025787 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Chip Fallback Account Verification (card issuer declines) → declined (support to confirm) | response_check | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR95_TS28 BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS28_TC1 | TC-025788 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification → approved (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS28_TC2 | TC-025789 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification → approved [Card Type 056] (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR95_TS28_TC3 | TC-025790 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | A -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR95_TS28_TC4 | TC-025791 | BUYPASS ATL105 Unocal Corporation Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification (card issuer declines) → declined (support to confirm) | response_check | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR95_TS83 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR95_TS83_TC1 | TC-025798 | BUYPASS ATL105 Unocal Corporation Proprietary SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Payment Tender Type sent empty → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |

## Scenarios without test cases

- BR95_TS29 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip
- BR95_TS30 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip
- BR95_TS31 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe
- BR95_TS32 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe
- BR95_TS33 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed
- BR95_TS34 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback
- BR95_TS35 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device
- BR95_TS36 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contact Chip
- BR95_TS37 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contactless Chip
- BR95_TS38 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Magnetic Stripe
- BR95_TS39 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Magnetic Stripe
- BR95_TS40 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Manual / Keyed
- BR95_TS41 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Chip Fallback
- BR95_TS42 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device
- BR95_TS43 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip
- BR95_TS44 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip
- BR95_TS45 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe
- BR95_TS46 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe
- BR95_TS47 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed
- BR95_TS48 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback
- BR95_TS49 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device
- BR95_TS50 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contact Chip
- BR95_TS51 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contactless Chip
- BR95_TS52 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Magnetic Stripe
- BR95_TS53 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe
- BR95_TS54 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Manual / Keyed
- BR95_TS55 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Chip Fallback
- BR95_TS56 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device
- BR95_TS57 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip
- BR95_TS58 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip
- BR95_TS59 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe
- BR95_TS60 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe
- BR95_TS61 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed
- BR95_TS62 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback
- BR95_TS63 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device
- BR95_TS64 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contact Chip
- BR95_TS65 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contactless Chip
- BR95_TS66 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Magnetic Stripe
- BR95_TS67 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Magnetic Stripe
- BR95_TS68 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Manual / Keyed
- BR95_TS69 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Chip Fallback
- BR95_TS70 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device
- BR95_TS71 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contact Chip
- BR95_TS72 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contactless Chip
- BR95_TS73 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Magnetic Stripe
- BR95_TS74 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe
- BR95_TS75 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Manual / Keyed
- BR95_TS76 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Chip Fallback
- BR95_TS77 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device
- BR95_TS78 BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Magnetic Stripe
- BR95_TS79 BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Contactless Magnetic Stripe
- BR95_TS80 BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Manual / Keyed
- BR95_TS81 BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Chip Fallback
- BR95_TS82 BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Contactless Mobile Commerce Device
- BR95_TS84 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip
- BR95_TS85 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe
- BR95_TS86 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe
- BR95_TS87 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed
- BR95_TS88 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback
- BR95_TS89 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device
- BR95_TS90 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contact Chip
- BR95_TS91 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contactless Chip
- BR95_TS92 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Magnetic Stripe
- BR95_TS93 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Magnetic Stripe
- BR95_TS94 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Manual / Keyed
- BR95_TS95 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Chip Fallback
- BR95_TS96 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device
- BR95_TS97 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contact Chip
- BR95_TS98 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contactless Chip
- BR95_TS99 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Magnetic Stripe
- BR95_TS100 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe
- BR95_TS101 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Manual / Keyed
- BR95_TS102 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Chip Fallback
- BR95_TS103 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device
- BR95_TS104 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip
- BR95_TS105 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip
- BR95_TS106 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe
- BR95_TS107 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe
- BR95_TS108 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed
- BR95_TS109 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback
- BR95_TS110 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device
- BR95_TS111 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contact Chip
- BR95_TS112 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contactless Chip
- BR95_TS113 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Magnetic Stripe
- BR95_TS114 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Magnetic Stripe
- BR95_TS115 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Manual / Keyed
- BR95_TS116 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Chip Fallback
- BR95_TS117 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device
- BR95_TS118 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contact Chip
- BR95_TS119 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contactless Chip
- BR95_TS120 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Magnetic Stripe
- BR95_TS121 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe
- BR95_TS122 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Manual / Keyed
- BR95_TS123 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Chip Fallback
- BR95_TS124 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device
- BR95_TS125 BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Magnetic Stripe
- BR95_TS126 BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Contactless Magnetic Stripe
- BR95_TS127 BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Manual / Keyed
- BR95_TS128 BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Chip Fallback
- BR95_TS129 BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Contactless Mobile Commerce Device
- BR95_TS130 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip
- BR95_TS131 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contactless Chip
- BR95_TS132 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Magnetic Stripe
- BR95_TS133 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe
- BR95_TS134 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Manual / Keyed
- BR95_TS135 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Chip Fallback
- BR95_TS136 BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device
- BR95_TS137 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contact Chip
- BR95_TS138 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – EMV Contactless Chip
- BR95_TS139 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Magnetic Stripe
- BR95_TS140 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Magnetic Stripe
- BR95_TS141 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Manual / Keyed
- BR95_TS142 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Chip Fallback
- BR95_TS143 BUYPASS ATL105 Unocal Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device
- BR95_TS144 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contact Chip
- BR95_TS145 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – EMV Contactless Chip
- BR95_TS146 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Magnetic Stripe
- BR95_TS147 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe
- BR95_TS148 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Manual / Keyed
- BR95_TS149 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Chip Fallback
- BR95_TS150 BUYPASS ATL105 Unocal Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device
- BR95_TS151 BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Magnetic Stripe
- BR95_TS152 BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Contactless Magnetic Stripe
- BR95_TS153 BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Manual / Keyed
- BR95_TS154 BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Chip Fallback
- BR95_TS155 BUYPASS ATL105 Unocal Corporation Proprietary Account Verification – Contactless Mobile Commerce Device

## Planned but not generated

- BR95_TS1 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR95_TS1 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR95_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 74 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS2 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR95_TS2 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR95_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 75 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS3 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR95_TS3 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR95_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 73 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS4 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR95_TS4 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR95_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 78 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS5 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR95_TS5 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR95_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 78 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS6 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR95_TS6 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR95_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 78 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS7 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR95_TS7 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR95_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 79 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS8 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_PURCHASE
- BR95_TS8 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_PURCHASE
- BR95_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 133 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 131 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 131 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 134 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 134 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 134 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 134 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 134 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS16 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_AUTH_ONLY
- BR95_TS16 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_AUTH_ONLY
- BR95_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 131 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS17 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR95_TS17 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR95_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 137 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS18 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR95_TS18 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR95_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 137 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS19 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR95_TS19 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR95_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 137 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS20 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR95_TS20 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR95_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 138 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS21 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR95_TS21 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR95_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 138 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS22 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR95_TS22 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR95_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 138 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS23 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR95_TS23 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR95_TS23 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS23 : TEMPLATE_NOT_FOR_SCENARIO: 138 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS24 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR95_TS24 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR95_TS24 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS24 : TEMPLATE_NOT_FOR_SCENARIO: 138 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS25 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR95_TS25 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR95_TS25 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS25 : TEMPLATE_NOT_FOR_SCENARIO: 140 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS26 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR95_TS26 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR95_TS26 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS26 : TEMPLATE_NOT_FOR_SCENARIO: 140 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS27 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR95_TS27 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR95_TS27 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS27 : TEMPLATE_NOT_FOR_SCENARIO: 140 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS28 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR95_TS28 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR95_TS28 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS28 : TEMPLATE_NOT_FOR_SCENARIO: 140 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS29 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS29 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS29 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS29 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS30 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS30 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS30 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS30 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS31 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS31 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS31 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS31 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS32 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS32 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS32 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS32 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS33 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS33 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS33 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS33 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS34 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS34 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS34 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS34 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS35 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS35 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS35 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS35 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS36 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS36 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS36 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS36 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS37 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS37 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS37 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS37 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS38 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS38 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS38 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS38 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS39 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS39 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS39 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS39 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS40 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS40 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS40 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS40 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS41 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS41 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS41 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS41 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS42 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS42 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR95_TS42 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS42 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS43 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS43 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS43 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS43 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS44 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS44 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS44 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS44 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS45 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS45 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS45 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS45 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS46 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS46 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS46 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS46 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS47 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS47 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS47 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS47 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS48 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS48 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS48 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS48 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS49 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS49 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS49 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS49 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS50 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS50 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS50 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS50 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS51 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS51 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS51 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS51 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS52 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS52 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS52 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS52 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS53 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS53 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS53 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS53 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS54 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS54 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS54 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS54 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS55 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS55 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS55 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS55 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS56 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS56 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR95_TS56 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS56 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS83 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS83 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS83 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS83 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS84 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS84 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS84 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS84 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS85 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS85 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS85 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS85 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS86 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS86 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS86 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS86 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS87 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS87 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS87 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS87 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS88 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS88 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS88 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS88 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS89 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS89 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS89 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS89 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS90 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS90 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS90 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS90 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS91 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS91 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS91 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS91 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS92 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS92 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS92 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS92 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS93 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS93 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS93 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS93 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS94 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS94 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS94 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS94 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS95 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS95 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS95 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS95 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS96 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS96 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS96 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS96 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS97 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS97 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS97 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS97 : TEMPLATE_NOT_FOR_SCENARIO: 20 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS98 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS98 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS98 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS98 : TEMPLATE_NOT_FOR_SCENARIO: 20 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS99 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS99 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS99 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS99 : TEMPLATE_NOT_FOR_SCENARIO: 20 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS100 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS100 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS100 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS100 : TEMPLATE_NOT_FOR_SCENARIO: 20 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS101 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS101 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS101 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS101 : TEMPLATE_NOT_FOR_SCENARIO: 20 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS102 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS102 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS102 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS102 : TEMPLATE_NOT_FOR_SCENARIO: 20 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS103 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS103 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR95_TS103 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR95_TS103 : TEMPLATE_NOT_FOR_SCENARIO: 20 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR95_TS57 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS58 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS59 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS60 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS61 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS62 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS63 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS64 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS65 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS66 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS67 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS68 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS69 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS70 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS71 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS72 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS73 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS74 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS75 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS76 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS77 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS78 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS79 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS80 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS81 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS82 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS104 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS105 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS106 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS107 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS108 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS109 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS110 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS111 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS112 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS113 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS114 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS115 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS116 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS117 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS118 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS119 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS120 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS121 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS122 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS123 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS124 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS125 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS126 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS127 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS128 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS129 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS130 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS131 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS132 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS133 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS134 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS135 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS136 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS137 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS138 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS139 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS140 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS141 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS142 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS143 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS144 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS145 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS146 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS147 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS148 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS149 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS150 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS151 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS152 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS153 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS154 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR95_TS155 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

22 of 22 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (48)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |

## Validation findings

- T3_entry_lifecycle: TC-025474 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025475 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025476 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025477 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025479 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025480 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025480 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025480 step 4: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025481 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025482 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-025601 step 1: required Segment 123 not populated
- T3_entry_lifecycle: TC-025659 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025660 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025660 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025661 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025661 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025662 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025663 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025664 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025666 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025742 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-025743 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- no_baseline: scenario TS-ATL105-PROPRIETARY-UNOCAL_CORPORATION-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED (BUYPASS ATL105 Unocal Corporation Proprietary Purchase/Capture – EMV Contact Chip) has test cases but no positive baseline
