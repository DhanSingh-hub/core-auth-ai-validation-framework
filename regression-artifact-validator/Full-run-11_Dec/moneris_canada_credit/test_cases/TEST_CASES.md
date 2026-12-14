# Test cases - BR14 BUYPASS ATL105 Moneris (Canada) Credit

Build `full-atl105-ab21d9e8c3`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 225 |
| Test cases | 432 |
| By status | pending_sme: 427, blocked_no_test_data: 5 |
| By polarity | Positive: 391, Negative: 41 |
| Verification | PASS: 432 |
| Verification level | PASS: 381, PASS_WITH_ADVISORIES: 51 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 172, ASSERT: 171, INFER: 89 |
| Scenarios with test cases | 42 / 225 |
| Validation | 44 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 91 |
| decision_table Decision table | 38 |
| valid_flow Valid flow | 150 |
| fault_recovery Fault / recovery | 9 |
| idempotency_retry Idempotency / duplicate / retry | 7 |
| running_total Running total / state | 69 |
| response_check Response / oracle check | 33 |
| invalid_transition Invalid state transition | 13 |
| pairwise Interaction (pairwise) | 8 |
| single_rule_broken Single rule broken | 14 |

## BR14 BUYPASS ATL105 Moneris (Canada) Credit


### BR14_TS1 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS1_TC1 | TC-006137 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined | single_rule_broken | EMV Financial Transaction Request | 1 (FLAG) | pending_sme |
| BR14_TS1_TC2 | TC-005607 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR14_TS1_TC3 | TC-005609 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS1_TC4 | TC-005610 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS1_TC5 | TC-005611 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS1_TC6 | TC-005612 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS1_TC7 | TC-005614 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS1_TC8 | TC-005615 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS1_TC9 | TC-005621 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR14_TS1_TC10 | TC-005622 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS1_TC11 | TC-005623 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS1_TC12 | TC-005624 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides | decision_table | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR14_TS1_TC13 | TC-005626 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS1_TC14 | TC-005627 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS1_TC15 | TC-005628 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS1_TC16 | TC-005629 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS1_TC17 | TC-005630 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS1_TC18 | TC-005631 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS1_TC19 | TC-005632 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS1_TC20 | TC-005633 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR14_TS1_TC21 | TC-005634 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS1_TC22 | TC-005635 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS1_TC23 | TC-005636 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS1_TC24 | TC-005639 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS1_TC25 | TC-005641 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR14_TS2 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS2_TC1 | TC-006134 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field Terminal Identifier sent empty → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR14_TS2_TC2 | TC-005642 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR14_TS2_TC3 | TC-005644 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS2_TC4 | TC-005645 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS2_TC5 | TC-005646 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS2_TC6 | TC-005647 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS2_TC7 | TC-005649 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS2_TC8 | TC-005650 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS2_TC9 | TC-005656 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR14_TS2_TC10 | TC-005657 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS2_TC11 | TC-005658 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS2_TC12 | TC-005660 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS2_TC13 | TC-005661 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS2_TC14 | TC-005662 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS2_TC15 | TC-005663 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS2_TC16 | TC-005664 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS2_TC17 | TC-005665 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS2_TC18 | TC-005666 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS2_TC19 | TC-005667 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR14_TS2_TC20 | TC-005668 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS2_TC21 | TC-005669 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS2_TC22 | TC-005670 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS2_TC23 | TC-005673 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS2_TC24 | TC-005675 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR14_TS3 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS3_TC1 | TC-005676 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR14_TS3_TC2 | TC-005678 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS3_TC3 | TC-005679 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS3_TC4 | TC-005680 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS3_TC5 | TC-005681 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS3_TC6 | TC-005683 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS3_TC7 | TC-005684 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS3_TC8 | TC-005690 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR14_TS3_TC9 | TC-005691 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR14_TS3_TC10 | TC-005692 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS3_TC11 | TC-005693 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS3_TC12 | TC-005694 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS3_TC13 | TC-005695 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | pending_sme |
| BR14_TS3_TC14 | TC-005696 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS3_TC15 | TC-005697 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS3_TC16 | TC-005698 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS3_TC17 | TC-005699 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS3_TC18 | TC-005700 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS3_TC19 | TC-005701 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS3_TC20 | TC-005702 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS3_TC21 | TC-005703 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR14_TS3_TC22 | TC-005704 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS3_TC23 | TC-005705 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS3_TC24 | TC-005706 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS3_TC25 | TC-005709 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS3_TC26 | TC-005711 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS3_TC27 | TC-005712 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR14_TS4 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS4_TC1 | TC-005713 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR14_TS4_TC2 | TC-005715 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS4_TC3 | TC-005716 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS4_TC4 | TC-005717 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS4_TC5 | TC-005718 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS4_TC6 | TC-005720 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS4_TC7 | TC-005721 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS4_TC8 | TC-005727 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR14_TS4_TC9 | TC-005728 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS4_TC10 | TC-005729 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS4_TC11 | TC-005730 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS4_TC12 | TC-005731 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS4_TC13 | TC-005732 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS4_TC14 | TC-005733 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS4_TC15 | TC-005734 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS4_TC16 | TC-005735 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS4_TC17 | TC-005736 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS4_TC18 | TC-005737 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR14_TS4_TC19 | TC-005738 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS4_TC20 | TC-005739 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS4_TC21 | TC-005740 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS4_TC22 | TC-005743 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS4_TC23 | TC-005745 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR14_TS5 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS5_TC1 | TC-005746 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR14_TS5_TC2 | TC-005748 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS5_TC3 | TC-005749 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS5_TC4 | TC-005750 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS5_TC5 | TC-005751 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS5_TC6 | TC-005753 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS5_TC7 | TC-005754 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS5_TC8 | TC-005760 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR14_TS5_TC9 | TC-005761 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS5_TC10 | TC-005762 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS5_TC11 | TC-005763 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS5_TC12 | TC-005764 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS5_TC13 | TC-005765 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS5_TC14 | TC-005766 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS5_TC15 | TC-005767 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS5_TC16 | TC-005768 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS5_TC17 | TC-005769 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS5_TC18 | TC-005770 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR14_TS5_TC19 | TC-005771 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS5_TC20 | TC-005772 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS5_TC21 | TC-005773 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS5_TC22 | TC-005776 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS5_TC23 | TC-005778 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR14_TS6 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS6_TC1 | TC-005779 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR14_TS6_TC2 | TC-005781 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS6_TC3 | TC-005782 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS6_TC4 | TC-005783 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS6_TC5 | TC-005784 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS6_TC6 | TC-005786 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS6_TC7 | TC-005787 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS6_TC8 | TC-005793 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR14_TS6_TC9 | TC-005794 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS6_TC10 | TC-005795 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS6_TC11 | TC-005796 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS6_TC12 | TC-005797 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS6_TC13 | TC-005798 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS6_TC14 | TC-005799 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS6_TC15 | TC-005800 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS6_TC16 | TC-005801 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS6_TC17 | TC-005802 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS6_TC18 | TC-005803 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR14_TS6_TC19 | TC-005804 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS6_TC20 | TC-005805 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS6_TC21 | TC-005806 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS6_TC22 | TC-005809 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR14_TS6_TC23 | TC-005811 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR14_TS7 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS7_TC1 | TC-005812 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR14_TS7_TC2 | TC-005814 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR14_TS7_TC3 | TC-005815 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR14_TS7_TC4 | TC-005816 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR14_TS7_TC5 | TC-005817 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR14_TS7_TC6 | TC-005819 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR14_TS7_TC7 | TC-005820 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR14_TS7_TC8 | TC-005826 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR14_TS7_TC9 | TC-005827 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR14_TS7_TC10 | TC-005828 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR14_TS7_TC11 | TC-005829 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR14_TS7_TC12 | TC-005830 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR14_TS7_TC13 | TC-005831 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR14_TS7_TC14 | TC-005832 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR14_TS7_TC15 | TC-005833 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR14_TS7_TC16 | TC-005834 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR14_TS7_TC17 | TC-005835 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR14_TS7_TC18 | TC-005836 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR14_TS7_TC19 | TC-005837 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR14_TS7_TC20 | TC-005838 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR14_TS7_TC21 | TC-005839 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR14_TS7_TC22 | TC-005840 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR14_TS7_TC23 | TC-005842 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR14_TS7_TC24 | TC-005843 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR14_TS7_TC25 | TC-005845 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR14_TS8 BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Purchase – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS8_TC1 | TC-005846 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase → approved (to confirm) | happy_path | 6 | 1: 0 (FLAG) | pending_sme |
| BR14_TS8_TC2 | TC-005847 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal → approved | valid_flow | 6 -> C | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS8_TC3 | TC-005848 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Time-out Reversal → approved | valid_flow | 6 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS8_TC4 | TC-005849 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal → approved | fault_recovery | 6 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS8_TC5 | TC-005850 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal, then Mail/Phone Purchase (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 6 -> Z -> 6 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR14_TS8_TC6 | TC-005851 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> C -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS8_TC7 | TC-005852 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS8_TC8 | TC-005853 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS8_TC9 | TC-005855 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) | response_check | 6 | 1: 4 (FLAG) | pending_sme |

### BR14_TS9 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS9_TC1 | TC-005856 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR14_TS9_TC2 | TC-005857 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR14_TS9_TC3 | TC-005858 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR14_TS9_TC4 | TC-005859 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS9_TC5 | TC-005860 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR14_TS9_TC6 | TC-005861 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR14_TS9_TC7 | TC-005862 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS9_TC8 | TC-005863 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS9_TC9 | TC-005864 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR14_TS9_TC10 | TC-005865 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR14_TS9_TC11 | TC-005866 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS9_TC12 | TC-005867 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS9_TC13 | TC-005868 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR14_TS9_TC14 | TC-005869 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS9_TC15 | TC-005870 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS9_TC16 | TC-005871 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS9_TC17 | TC-005872 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved | pairwise | 3 | 1: 2 (ASSERT) | pending_sme |
| BR14_TS9_TC18 | TC-005873 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR14_TS10 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS10_TC1 | TC-006132 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only Required field Account Number omitted → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR14_TS10_TC2 | TC-006138 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only Approval Number contains a character outside its character type (AN) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR14_TS10_TC3 | TC-005875 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR14_TS10_TC4 | TC-005876 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR14_TS10_TC5 | TC-005877 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR14_TS10_TC6 | TC-005878 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS10_TC7 | TC-005879 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR14_TS10_TC8 | TC-005880 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR14_TS10_TC9 | TC-005881 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS10_TC10 | TC-005882 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS10_TC11 | TC-005883 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR14_TS10_TC12 | TC-005884 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR14_TS10_TC13 | TC-005885 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS10_TC14 | TC-005886 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS10_TC15 | TC-005887 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR14_TS10_TC16 | TC-005888 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS10_TC17 | TC-005889 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS10_TC18 | TC-005890 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS10_TC19 | TC-005891 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved | pairwise | 3 | 1: 2 (ASSERT) | pending_sme |
| BR14_TS10_TC20 | TC-005892 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR14_TS11 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS11_TC1 | TC-005894 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR14_TS11_TC2 | TC-005895 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR14_TS11_TC3 | TC-005896 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR14_TS11_TC4 | TC-005897 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS11_TC5 | TC-005898 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR14_TS11_TC6 | TC-005899 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR14_TS11_TC7 | TC-005900 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS11_TC8 | TC-005901 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS11_TC9 | TC-005902 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR14_TS11_TC10 | TC-005903 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR14_TS11_TC11 | TC-005904 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR14_TS11_TC12 | TC-005905 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS11_TC13 | TC-005906 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS11_TC14 | TC-005907 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS11_TC15 | TC-005908 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR14_TS12 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS12_TC1 | TC-005910 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR14_TS12_TC2 | TC-005911 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR14_TS12_TC3 | TC-005912 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR14_TS12_TC4 | TC-005913 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS12_TC5 | TC-005914 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR14_TS12_TC6 | TC-005915 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR14_TS12_TC7 | TC-005916 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS12_TC8 | TC-005917 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS12_TC9 | TC-005918 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR14_TS12_TC10 | TC-005919 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR14_TS12_TC11 | TC-005920 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR14_TS12_TC12 | TC-005921 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS12_TC13 | TC-005922 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS12_TC14 | TC-005923 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS12_TC15 | TC-005924 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR14_TS13 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS13_TC1 | TC-005926 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR14_TS13_TC2 | TC-005927 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR14_TS13_TC3 | TC-005928 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR14_TS13_TC4 | TC-005929 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS13_TC5 | TC-005930 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR14_TS13_TC6 | TC-005931 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR14_TS13_TC7 | TC-005932 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS13_TC8 | TC-005933 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS13_TC9 | TC-005934 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR14_TS13_TC10 | TC-005935 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR14_TS13_TC11 | TC-005936 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR14_TS13_TC12 | TC-005937 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS13_TC13 | TC-005938 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS13_TC14 | TC-005939 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS13_TC15 | TC-005940 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR14_TS14 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS14_TC1 | TC-005942 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR14_TS14_TC2 | TC-005943 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR14_TS14_TC3 | TC-005944 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR14_TS14_TC4 | TC-005945 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS14_TC5 | TC-005946 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR14_TS14_TC6 | TC-005947 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR14_TS14_TC7 | TC-005948 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS14_TC8 | TC-005949 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS14_TC9 | TC-005950 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR14_TS14_TC10 | TC-005951 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR14_TS14_TC11 | TC-005952 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR14_TS14_TC12 | TC-005953 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS14_TC13 | TC-005954 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS14_TC14 | TC-005955 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS14_TC15 | TC-005956 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR14_TS15 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS15_TC1 | TC-005958 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR14_TS15_TC2 | TC-005959 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR14_TS15_TC3 | TC-005960 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR14_TS15_TC4 | TC-005961 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR14_TS15_TC5 | TC-005962 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR14_TS15_TC6 | TC-005963 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR14_TS15_TC7 | TC-005964 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR14_TS15_TC8 | TC-005965 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR14_TS15_TC9 | TC-005966 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR14_TS15_TC10 | TC-005967 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 3 -> 3 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR14_TS15_TC11 | TC-005968 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR14_TS15_TC12 | TC-005969 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR14_TS15_TC13 | TC-005970 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR14_TS15_TC14 | TC-005971 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR14_TS15_TC15 | TC-005972 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR14_TS15_TC16 | TC-005973 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR14_TS16 BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Authorization Only – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS16_TC1 | TC-005974 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only → approved (to confirm) | happy_path | B | 1: 2 (FLAG) | pending_sme |
| BR14_TS16_TC2 | TC-005975 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only with Currency Code Information → approved | happy_path | B | 1: 2 (ASSERT) | pending_sme |
| BR14_TS16_TC3 | TC-005976 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Cancellation → approved | valid_flow | B -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR14_TS16_TC4 | TC-005977 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase → approved | valid_flow | B -> 6 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS16_TC5 | TC-005978 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | B -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR14_TS16_TC6 | TC-005979 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | B -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS16_TC7 | TC-005980 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase, then Totals Request (totals before/after the flow) → approved | running_total | B -> 6 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS16_TC8 | TC-005981 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | B -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS16_TC9 | TC-005982 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase (card issuer declines) → declined | response_check | B -> 6 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR14_TS16_TC10 | TC-005984 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) | response_check | B | 1: 3 (FLAG) | pending_sme |
| BR14_TS16_TC11 | TC-005985 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |
| BR14_TS16_TC12 | TC-005986 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |
| BR14_TS16_TC13 | TC-005987 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 02 (Magnetic Stripe, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |
| BR14_TS16_TC14 | TC-005988 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 91 (Contactless Magnetic Stripe, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |
| BR14_TS16_TC15 | TC-005989 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 79 (Chip Fallback, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |
| BR14_TS16_TC16 | TC-005990 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 82 (Contactless Mobile Commerce Device, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |

### BR14_TS17 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS17_TC1 | TC-006139 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return Local Date and Local Time one byte over its documented maximum length (10) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR14_TS17_TC2 | TC-005991 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR14_TS17_TC3 | TC-005992 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS17_TC4 | TC-005993 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS17_TC5 | TC-005994 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS17_TC6 | TC-005995 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm) | pairwise | 7 | 1: 0 (FLAG) | pending_sme |

### BR14_TS18 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS18_TC1 | TC-006133 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Account Number one byte over its documented maximum length (24) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR14_TS18_TC2 | TC-005997 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR14_TS18_TC3 | TC-005998 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS18_TC4 | TC-005999 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS18_TC5 | TC-006000 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS18_TC6 | TC-006001 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm) | pairwise | 7 | 1: 0 (FLAG) | pending_sme |

### BR14_TS19 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Magnetic Stripe (spec_implied)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS19_TC1 | TC-006003 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR14_TS19_TC2 | TC-006004 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS19_TC3 | TC-006005 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS19_TC4 | TC-006006 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR14_TS20 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS20_TC1 | TC-006008 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR14_TS20_TC2 | TC-006009 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS20_TC3 | TC-006010 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS20_TC4 | TC-006011 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR14_TS21 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS21_TC1 | TC-006013 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR14_TS21_TC2 | TC-006014 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS21_TC3 | TC-006015 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS21_TC4 | TC-006016 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR14_TS22 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS22_TC1 | TC-006018 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR14_TS22_TC2 | TC-006019 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS22_TC3 | TC-006020 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS22_TC4 | TC-006021 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR14_TS23 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS23_TC1 | TC-006023 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR14_TS23_TC2 | TC-006024 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR14_TS23_TC3 | TC-006025 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR14_TS23_TC4 | TC-006026 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR14_TS23_TC5 | TC-006027 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR14_TS24 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contact Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS24_TC1 | TC-006028 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR14_TS24_TC2 | TC-006029 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS24_TC3 | TC-006030 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry on a POS terminal with offline pin → approved | pairwise | E | 1: approved (any of 0) (INFER) | pending_sme |

### BR14_TS25 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contactless Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS25_TC1 | TC-006136 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Terminal Identifier one byte over its documented maximum length (22) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR14_TS25_TC2 | TC-006032 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR14_TS25_TC3 | TC-006033 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR14_TS25_TC4 | TC-006034 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry on a POS terminal with offline pin → approved | pairwise | E | 1: approved (any of 0) (INFER) | pending_sme |

### BR14_TS26 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Magnetic Stripe (spec_implied)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS26_TC1 | TC-006135 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry Required field Terminal Identifier omitted → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR14_TS26_TC2 | TC-006036 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR14_TS26_TC3 | TC-006037 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR14_TS27 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS27_TC1 | TC-006039 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR14_TS27_TC2 | TC-006040 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR14_TS28 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS28_TC1 | TC-006042 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR14_TS28_TC2 | TC-006043 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR14_TS29 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS29_TC1 | TC-006045 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR14_TS29_TC2 | TC-006046 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Chip Fallback Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR14_TS30 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS30_TC1 | TC-006048 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR14_TS30_TC2 | TC-006049 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR14_TS30_TC3 | TC-006050 | BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR14_TS155 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS155_TC1 | TC-006051 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture → approved (to confirm) | happy_path | 4 | 1: 0 (FLAG) | pending_sme |
| BR14_TS155_TC2 | TC-006053 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture with Purchase Card Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR14_TS155_TC3 | TC-006054 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS155_TC4 | TC-006056 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 4 | 1: 4 (ASSERT) | pending_sme |

### BR14_TS156 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS156_TC1 | TC-006057 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture → approved (to confirm) | happy_path | 4 | 1: 0 (FLAG) | pending_sme |
| BR14_TS156_TC2 | TC-006059 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture with Purchase Card Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR14_TS156_TC3 | TC-006060 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS156_TC4 | TC-006062 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 4 | 1: 4 (ASSERT) | pending_sme |

### BR14_TS157 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS157_TC1 | TC-006063 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 4 | 1: 0 (FLAG) | pending_sme |
| BR14_TS157_TC2 | TC-006065 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture with Purchase Card Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR14_TS157_TC3 | TC-006066 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS157_TC4 | TC-006068 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 4 | 1: 4 (ASSERT) | pending_sme |

### BR14_TS158 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS158_TC1 | TC-006069 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 4 | 1: 0 (FLAG) | pending_sme |
| BR14_TS158_TC2 | TC-006071 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture with Purchase Card Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR14_TS158_TC3 | TC-006072 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS158_TC4 | TC-006074 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 4 | 1: 4 (ASSERT) | pending_sme |

### BR14_TS159 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS159_TC1 | TC-006075 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 4 | 1: not stated by the spec (FLAG) | pending_sme |
| BR14_TS159_TC2 | TC-006077 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture with Purchase Card Data Segment sent → approved (support to confirm) | decision_table | 4 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR14_TS159_TC3 | TC-006078 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 4 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR14_TS159_TC4 | TC-006080 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (support to confirm) | response_check | 4 | 1: not stated by the spec (FLAG) | pending_sme |

### BR14_TS160 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS160_TC1 | TC-006081 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only → approved (to confirm) | happy_path | 5 | 1: 2 (FLAG) | pending_sme |
| BR14_TS160_TC2 | TC-006082 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Cancellation → approved | valid_flow | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR14_TS160_TC3 | TC-006083 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS160_TC4 | TC-006084 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 5 -> 4 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR14_TS160_TC5 | TC-006085 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #1] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS160_TC6 | TC-006086 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #1] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS160_TC7 | TC-006087 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 5 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR14_TS160_TC8 | TC-006088 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 5 -> 5 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR14_TS160_TC9 | TC-006089 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #2] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS160_TC10 | TC-006090 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #2] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS160_TC11 | TC-006091 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 5 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |

### BR14_TS161 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS161_TC1 | TC-006092 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only → approved (to confirm) | happy_path | 5 | 1: 2 (FLAG) | pending_sme |
| BR14_TS161_TC2 | TC-006093 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Cancellation → approved | valid_flow | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR14_TS161_TC3 | TC-006094 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS161_TC4 | TC-006095 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 5 -> 4 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR14_TS161_TC5 | TC-006096 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #1] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS161_TC6 | TC-006097 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #1] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS161_TC7 | TC-006098 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 5 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR14_TS161_TC8 | TC-006099 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 5 -> 5 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR14_TS161_TC9 | TC-006100 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #2] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS161_TC10 | TC-006101 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #2] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS161_TC11 | TC-006102 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 5 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |

### BR14_TS162 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS162_TC1 | TC-006103 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 5 | 1: 2 (FLAG) | pending_sme |
| BR14_TS162_TC2 | TC-006104 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR14_TS162_TC3 | TC-006105 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS162_TC4 | TC-006106 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 5 -> 4 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR14_TS162_TC5 | TC-006107 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS162_TC6 | TC-006108 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS162_TC7 | TC-006109 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 5 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR14_TS162_TC8 | TC-006110 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 5 -> 5 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR14_TS162_TC9 | TC-006111 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 5 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |

### BR14_TS163 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS163_TC1 | TC-006112 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 5 | 1: 2 (FLAG) | pending_sme |
| BR14_TS163_TC2 | TC-006113 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR14_TS163_TC3 | TC-006114 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR14_TS163_TC4 | TC-006115 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 5 -> 4 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR14_TS163_TC5 | TC-006116 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS163_TC6 | TC-006117 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR14_TS163_TC7 | TC-006118 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 5 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR14_TS163_TC8 | TC-006119 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 5 -> 5 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR14_TS163_TC9 | TC-006120 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 5 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |

### BR14_TS164 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS164_TC1 | TC-006121 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm) | happy_path | 5 | 1: not stated by the spec (FLAG) | pending_sme |
| BR14_TS164_TC2 | TC-006122 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 5 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR14_TS164_TC3 | TC-006123 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 5 -> 4 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR14_TS164_TC4 | TC-006124 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 5 -> 4 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR14_TS164_TC5 | TC-006125 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 5 -> 4 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR14_TS164_TC6 | TC-006126 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 5 -> 4 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR14_TS164_TC7 | TC-006127 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm) | valid_flow | 5 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR14_TS164_TC8 | TC-006128 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 5 -> 5 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR14_TS164_TC9 | TC-006129 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 5 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |

### BR14_TS165 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS165_TC1 | TC-006130 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE MCC 5542 CAT EMV Contact Chip Purchase/Capture on a CAT terminal with offline pin → approved | pairwise | 4 | 1: 0 (ASSERT) | pending_sme |

### BR14_TS166 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR14_TS166_TC1 | TC-006131 | BUYPASS ATL105 Moneris (Canada) Credit SAMPLE MCC 5542 CAT EMV Contactless Chip Purchase/Capture on a CAT terminal with offline pin → approved | pairwise | 4 | 1: 0 (ASSERT) | pending_sme |

## Scenarios without test cases

- BR14_TS31 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip
- BR14_TS32 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip
- BR14_TS33 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe
- BR14_TS34 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe
- BR14_TS35 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR14_TS36 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip
- BR14_TS37 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip
- BR14_TS38 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe
- BR14_TS39 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe
- BR14_TS40 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device
- BR14_TS41 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip
- BR14_TS42 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip
- BR14_TS43 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe
- BR14_TS44 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe
- BR14_TS45 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed
- BR14_TS46 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback
- BR14_TS47 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR14_TS48 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip
- BR14_TS49 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip
- BR14_TS50 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe
- BR14_TS51 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe
- BR14_TS52 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed
- BR14_TS53 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback
- BR14_TS54 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device
- BR14_TS55 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip
- BR14_TS56 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip
- BR14_TS57 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe
- BR14_TS58 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe
- BR14_TS59 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR14_TS60 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip
- BR14_TS61 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip
- BR14_TS62 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe
- BR14_TS63 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe
- BR14_TS64 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device
- BR14_TS65 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip
- BR14_TS66 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip
- BR14_TS67 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe
- BR14_TS68 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe
- BR14_TS69 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed
- BR14_TS70 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback
- BR14_TS71 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR14_TS72 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip
- BR14_TS73 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip
- BR14_TS74 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Magnetic Stripe
- BR14_TS75 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Magnetic Stripe
- BR14_TS76 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Manual / Keyed
- BR14_TS77 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Chip Fallback
- BR14_TS78 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device
- BR14_TS79 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contact Chip
- BR14_TS80 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contactless Chip
- BR14_TS81 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Magnetic Stripe
- BR14_TS82 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Magnetic Stripe
- BR14_TS83 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Manual / Keyed
- BR14_TS84 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Chip Fallback
- BR14_TS85 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Mobile Commerce Device
- BR14_TS86 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip
- BR14_TS87 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip
- BR14_TS88 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe
- BR14_TS89 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe
- BR14_TS90 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR14_TS91 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip
- BR14_TS92 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip
- BR14_TS93 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe
- BR14_TS94 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe
- BR14_TS95 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device
- BR14_TS96 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip
- BR14_TS97 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip
- BR14_TS98 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe
- BR14_TS99 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe
- BR14_TS100 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed
- BR14_TS101 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback
- BR14_TS102 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR14_TS103 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip
- BR14_TS104 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip
- BR14_TS105 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe
- BR14_TS106 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe
- BR14_TS107 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed
- BR14_TS108 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback
- BR14_TS109 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device
- BR14_TS110 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip
- BR14_TS111 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip
- BR14_TS112 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Magnetic Stripe
- BR14_TS113 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Magnetic Stripe
- BR14_TS114 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Manual / Keyed
- BR14_TS115 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Chip Fallback
- BR14_TS116 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device
- BR14_TS117 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contact Chip
- BR14_TS118 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contactless Chip
- BR14_TS119 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Magnetic Stripe
- BR14_TS120 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Magnetic Stripe
- BR14_TS121 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Manual / Keyed
- BR14_TS122 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Chip Fallback
- BR14_TS123 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Mobile Commerce Device
- BR14_TS124 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip
- BR14_TS125 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip
- BR14_TS126 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe
- BR14_TS127 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe
- BR14_TS128 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR14_TS129 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip
- BR14_TS130 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip
- BR14_TS131 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe
- BR14_TS132 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe
- BR14_TS133 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device
- BR14_TS134 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip
- BR14_TS135 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip
- BR14_TS136 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe
- BR14_TS137 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe
- BR14_TS138 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed
- BR14_TS139 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback
- BR14_TS140 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR14_TS141 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip
- BR14_TS142 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip
- BR14_TS143 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe
- BR14_TS144 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe
- BR14_TS145 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed
- BR14_TS146 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback
- BR14_TS147 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device
- BR14_TS148 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip
- BR14_TS149 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip
- BR14_TS150 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Magnetic Stripe
- BR14_TS151 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Magnetic Stripe
- BR14_TS152 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Manual / Keyed
- BR14_TS153 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Chip Fallback
- BR14_TS154 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device
- BR14_TS167 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe
- BR14_TS168 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe
- BR14_TS169 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR14_TS170 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip
- BR14_TS171 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip
- BR14_TS172 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe
- BR14_TS173 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe
- BR14_TS174 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed
- BR14_TS175 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback
- BR14_TS176 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR14_TS177 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip
- BR14_TS178 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip
- BR14_TS179 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe
- BR14_TS180 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe
- BR14_TS181 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed
- BR14_TS182 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback
- BR14_TS183 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device
- BR14_TS184 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip
- BR14_TS185 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip
- BR14_TS186 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Magnetic Stripe
- BR14_TS187 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Magnetic Stripe
- BR14_TS188 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Manual / Keyed
- BR14_TS189 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Chip Fallback
- BR14_TS190 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device
- BR14_TS191 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contact Chip
- BR14_TS192 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contactless Chip
- BR14_TS193 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Magnetic Stripe
- BR14_TS194 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Magnetic Stripe
- BR14_TS195 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Manual / Keyed
- BR14_TS196 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Chip Fallback
- BR14_TS197 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Mobile Commerce Device
- BR14_TS198 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip
- BR14_TS199 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip
- BR14_TS200 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe
- BR14_TS201 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe
- BR14_TS202 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed
- BR14_TS203 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback
- BR14_TS204 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR14_TS205 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip
- BR14_TS206 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip
- BR14_TS207 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe
- BR14_TS208 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe
- BR14_TS209 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed
- BR14_TS210 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback
- BR14_TS211 BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device
- BR14_TS212 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip
- BR14_TS213 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip
- BR14_TS214 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Magnetic Stripe
- BR14_TS215 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Magnetic Stripe
- BR14_TS216 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Manual / Keyed
- BR14_TS217 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Chip Fallback
- BR14_TS218 BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device
- BR14_TS219 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contact Chip
- BR14_TS220 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contactless Chip
- BR14_TS221 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Magnetic Stripe
- BR14_TS222 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Magnetic Stripe
- BR14_TS223 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Manual / Keyed
- BR14_TS224 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Chip Fallback
- BR14_TS225 BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Mobile Commerce Device

## Planned but not generated

- BR14_TS1 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS1 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 83 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS2 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS2 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 84 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS3 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS3 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 83 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS4 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS4 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 87 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS5 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS5 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 88 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS6 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS6 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 87 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS7 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS7 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 86 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS8 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_PURCHASE
- BR14_TS8 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_PURCHASE
- BR14_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 147 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 138 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 138 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 141 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 141 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 141 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 141 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 141 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS16 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_AUTH_ONLY
- BR14_TS16 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_AUTH_ONLY
- BR14_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 140 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS17 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR14_TS17 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR14_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 151 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS18 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR14_TS18 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR14_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 151 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS19 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR14_TS19 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR14_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 152 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS20 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR14_TS20 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR14_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 151 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS21 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR14_TS21 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR14_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 152 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS22 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR14_TS22 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR14_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 152 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS23 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR14_TS23 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR14_TS23 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS23 : TEMPLATE_NOT_FOR_SCENARIO: 152 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS24 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR14_TS24 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR14_TS24 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS24 : TEMPLATE_NOT_FOR_SCENARIO: 154 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS25 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR14_TS25 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR14_TS25 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS25 : TEMPLATE_NOT_FOR_SCENARIO: 154 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS26 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR14_TS26 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR14_TS26 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS26 : TEMPLATE_NOT_FOR_SCENARIO: 155 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS27 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR14_TS27 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR14_TS27 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS27 : TEMPLATE_NOT_FOR_SCENARIO: 155 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS28 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR14_TS28 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR14_TS28 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS28 : TEMPLATE_NOT_FOR_SCENARIO: 155 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS29 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR14_TS29 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR14_TS29 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS29 : TEMPLATE_NOT_FOR_SCENARIO: 155 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS30 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR14_TS30 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR14_TS30 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS30 : TEMPLATE_NOT_FOR_SCENARIO: 155 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS41 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS41 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS41 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS41 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS42 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS42 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS42 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS42 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS43 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS43 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS43 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS43 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS44 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS44 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS44 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS44 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS45 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS45 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS45 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS45 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS46 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS46 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS46 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS46 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS47 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS47 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS47 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS47 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS48 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS48 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS48 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS48 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS49 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS49 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS49 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS49 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS50 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS50 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS50 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS50 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS51 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS51 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS51 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS51 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS52 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS52 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS52 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS52 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS53 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS53 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS53 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS53 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS54 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS54 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR14_TS54 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS54 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS65 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS65 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS65 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS65 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS66 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS66 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS66 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS66 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS67 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS67 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS67 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS67 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS68 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS68 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS68 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS68 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS69 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS69 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS69 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS69 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS70 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS70 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS70 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS70 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS71 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS71 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS71 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS71 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS72 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS72 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS72 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS72 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS73 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS73 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS73 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS73 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS74 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS74 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS74 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS74 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS75 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS75 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS75 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS75 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS76 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS76 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS76 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS76 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS77 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS77 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS77 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS77 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS78 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS78 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS78 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS78 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS79 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS79 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS79 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS79 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS80 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS80 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS80 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS80 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS81 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS81 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS81 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS81 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS82 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS82 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS82 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS82 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS83 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS83 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS83 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS83 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS84 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS84 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS84 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS84 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS85 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS85 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR14_TS85 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS85 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS134 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS134 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS134 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS134 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS135 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS135 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS135 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS135 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS136 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS136 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS136 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS136 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS137 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS137 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS137 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS137 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS138 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS138 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS138 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS138 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS139 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS139 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS139 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS139 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS140 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS140 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS140 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS140 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS141 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS141 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS141 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS141 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS142 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS142 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS142 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS142 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS143 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS143 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS143 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS143 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS144 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS144 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS144 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS144 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS145 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS145 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS145 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS145 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS146 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS146 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS146 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS146 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS147 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS147 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS147 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS147 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS148 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS148 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS148 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS148 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS149 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS149 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS149 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS149 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS150 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS150 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS150 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS150 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS151 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS151 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS151 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS151 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS152 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS152 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS152 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS152 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS153 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS153 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS153 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS153 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS154 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS154 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR14_TS154 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS154 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS155 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS155 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS155 G-VF-bde6da21d3: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR14_TS155 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS155 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS156 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS156 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS156 G-VF-bde6da21d3: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR14_TS156 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS156 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS157 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS157 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS157 G-VF-bde6da21d3: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR14_TS157 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS157 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS158 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS158 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS158 G-VF-bde6da21d3: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR14_TS158 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS158 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS159 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS159 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS159 G-VF-bde6da21d3: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR14_TS159 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS159 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS160 G-VF-08cf228c6b: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR14_TS160 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS160 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS161 G-VF-08cf228c6b: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR14_TS161 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS161 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS162 G-VF-08cf228c6b: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR14_TS162 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS162 : TEMPLATE_NOT_FOR_SCENARIO: 26 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS163 G-VF-08cf228c6b: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR14_TS163 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS163 : TEMPLATE_NOT_FOR_SCENARIO: 26 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS164 G-VF-08cf228c6b: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR14_TS164 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS164 : TEMPLATE_NOT_FOR_SCENARIO: 26 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS165 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS165 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS165 G-VF-bde6da21d3: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR14_TS165 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS165 : TEMPLATE_NOT_FOR_SCENARIO: 29 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS166 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS166 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS166 G-VF-bde6da21d3: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR14_TS166 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS166 : TEMPLATE_NOT_FOR_SCENARIO: 29 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS167 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS167 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS167 G-VF-bde6da21d3: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR14_TS167 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS167 : TEMPLATE_NOT_FOR_SCENARIO: 30 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS168 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS168 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS168 G-VF-bde6da21d3: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR14_TS168 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS168 : TEMPLATE_NOT_FOR_SCENARIO: 30 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS169 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS169 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR14_TS169 G-VF-bde6da21d3: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR14_TS169 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR14_TS169 : TEMPLATE_NOT_FOR_SCENARIO: 30 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR14_TS31 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS32 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS33 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS34 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS35 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS36 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS37 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS38 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS39 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS40 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS55 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS56 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS57 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS58 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS59 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS60 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS61 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS62 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS63 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS64 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS86 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS87 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS88 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS89 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS90 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS91 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS92 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS93 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS94 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS95 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS96 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS97 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS98 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS99 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS100 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS101 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS102 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS103 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS104 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS105 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS106 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS107 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS108 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS109 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS110 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS111 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS112 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS113 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS114 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS115 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS116 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS117 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS118 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS119 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS120 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS121 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS122 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS123 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS124 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS125 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS126 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS127 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS128 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS129 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS130 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS131 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS132 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS133 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS170 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS171 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS172 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS173 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS174 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS175 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS176 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS177 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS178 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS179 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS180 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS181 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS182 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS183 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS184 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS185 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS186 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS187 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS188 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS189 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS190 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS191 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS192 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS193 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS194 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS195 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS196 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS197 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS198 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS199 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS200 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS201 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS202 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS203 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS204 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS205 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS206 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS207 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS208 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS209 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS210 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS211 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS212 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS213 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS214 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS215 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS216 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS217 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS218 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS219 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS220 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS221 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS222 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS223 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS224 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR14_TS225 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

29 of 29 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (59)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@MCC_5542 | S-MCC_5542-01: a leg category is not CAT-allowed (p.83) |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | S-MCC_5542-01: a leg category is not CAT-allowed (p.83) |
| scenario_without_test_cases | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | S-MCC_5542-01: a leg category is not CAT-allowed (p.83) |

## Validation findings

- T3_entry_lifecycle: TC-005697 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005698 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005699 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005700 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005702 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005703 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005703 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005703 step 4: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005704 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005705 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-005829 step 1: required Segment 123 not populated
- T3_entry_lifecycle: TC-005896 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005897 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005898 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005898 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005899 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005899 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005900 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005901 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005902 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005904 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005904 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005905 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005906 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005908 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006004 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006005 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-006053 step 1: required Segment 104 not populated
- T4_required_segment: TC-006059 step 1: required Segment 104 not populated
- T4_required_segment: TC-006065 step 1: required Segment 104 not populated
- T3_entry_lifecycle: TC-006066 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-006071 step 1: required Segment 104 not populated
- T4_required_segment: TC-006077 step 1: required Segment 104 not populated
- T3_entry_lifecycle: TC-006104 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006105 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006106 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006106 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006107 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006108 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006109 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006111 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006111 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- no_baseline: scenario TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@MCC_5542 (BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip) has test cases but no positive baseline
- no_baseline: scenario TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@MCC_5542 (BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip) has test cases but no positive baseline
