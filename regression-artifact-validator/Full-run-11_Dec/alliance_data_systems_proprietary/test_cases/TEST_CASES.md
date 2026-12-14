# Test cases - BR93 BUYPASS ATL105 Alliance Data Systems Proprietary

Build `full-atl105-2e93fa9707`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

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

## BR93 BUYPASS ATL105 Alliance Data Systems Proprietary


### BR93_TS1 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – EMV Contact Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS1_TC1 | TC-025006 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined | single_rule_broken | EMV Financial Transaction Request | 1 (FLAG) | pending_sme |
| BR93_TS1_TC2 | TC-024601 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR93_TS1_TC3 | TC-024602 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) [Card Type 056] | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR93_TS1_TC4 | TC-024604 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR93_TS1_TC5 | TC-024605 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR93_TS1_TC6 | TC-024606 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR93_TS1_TC7 | TC-024608 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR93_TS1_TC8 | TC-024609 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR93_TS1_TC9 | TC-024613 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR93_TS1_TC10 | TC-024614 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR93_TS1_TC11 | TC-024615 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR93_TS1_TC12 | TC-024616 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides | decision_table | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR93_TS1_TC13 | TC-024618 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR93_TS1_TC14 | TC-024619 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR93_TS1_TC15 | TC-024620 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR93_TS1_TC16 | TC-024621 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR93_TS1_TC17 | TC-024622 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR93_TS1_TC18 | TC-024623 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR93_TS1_TC19 | TC-024624 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR93_TS1_TC20 | TC-024625 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR93_TS1_TC21 | TC-024626 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR93_TS1_TC22 | TC-024627 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR93_TS1_TC23 | TC-024631 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR93_TS1_TC24 | TC-024633 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR93_TS2 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – EMV Contactless Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS2_TC1 | TC-025005 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Terminal Identifier one byte over its documented maximum length (22) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR93_TS2_TC2 | TC-024634 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR93_TS2_TC3 | TC-024635 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) [Card Type 056] | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR93_TS2_TC4 | TC-024637 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR93_TS2_TC5 | TC-024638 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR93_TS2_TC6 | TC-024639 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR93_TS2_TC7 | TC-024641 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR93_TS2_TC8 | TC-024642 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR93_TS2_TC9 | TC-024646 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR93_TS2_TC10 | TC-024647 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR93_TS2_TC11 | TC-024648 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR93_TS2_TC12 | TC-024650 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR93_TS2_TC13 | TC-024651 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR93_TS2_TC14 | TC-024652 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR93_TS2_TC15 | TC-024653 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR93_TS2_TC16 | TC-024654 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR93_TS2_TC17 | TC-024655 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR93_TS2_TC18 | TC-024656 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR93_TS2_TC19 | TC-024657 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR93_TS2_TC20 | TC-024658 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR93_TS2_TC21 | TC-024659 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR93_TS2_TC22 | TC-024663 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR93_TS2_TC23 | TC-024665 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR93_TS3 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS3_TC1 | TC-024666 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR93_TS3_TC2 | TC-024667 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 056] | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR93_TS3_TC3 | TC-024669 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR93_TS3_TC4 | TC-024670 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR93_TS3_TC5 | TC-024671 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR93_TS3_TC6 | TC-024673 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR93_TS3_TC7 | TC-024674 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR93_TS3_TC8 | TC-024678 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR93_TS3_TC9 | TC-024679 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR93_TS3_TC10 | TC-024680 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR93_TS3_TC11 | TC-024681 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR93_TS3_TC12 | TC-024682 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR93_TS3_TC13 | TC-024683 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | pending_sme |
| BR93_TS3_TC14 | TC-024684 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR93_TS3_TC15 | TC-024685 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR93_TS3_TC16 | TC-024686 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR93_TS3_TC17 | TC-024687 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR93_TS3_TC18 | TC-024688 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR93_TS3_TC19 | TC-024689 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR93_TS3_TC20 | TC-024690 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR93_TS3_TC21 | TC-024691 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR93_TS3_TC22 | TC-024692 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR93_TS3_TC23 | TC-024693 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR93_TS3_TC24 | TC-024697 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR93_TS3_TC25 | TC-024699 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR93_TS3_TC26 | TC-024700 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME | happy_path | S | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS3_TC27 | TC-024701 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR93_TS4 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS4_TC1 | TC-024702 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS4_TC2 | TC-024703 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS4_TC3 | TC-024705 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS4_TC4 | TC-024706 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS4_TC5 | TC-024707 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS4_TC6 | TC-024709 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS4_TC7 | TC-024710 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS4_TC8 | TC-024714 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS4_TC9 | TC-024715 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS4_TC10 | TC-024716 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS4_TC11 | TC-024717 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS4_TC12 | TC-024718 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS4_TC13 | TC-024719 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS4_TC14 | TC-024720 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS4_TC15 | TC-024721 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS4_TC16 | TC-024722 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS4_TC17 | TC-024723 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR93_TS4_TC18 | TC-024724 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS4_TC19 | TC-024725 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS4_TC20 | TC-024726 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS4_TC21 | TC-024729 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS4_TC22 | TC-024730 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS4_TC23 | TC-024732 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR93_TS5 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS5_TC1 | TC-024733 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS5_TC2 | TC-024734 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS5_TC3 | TC-024736 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS5_TC4 | TC-024737 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS5_TC5 | TC-024738 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS5_TC6 | TC-024740 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS5_TC7 | TC-024741 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS5_TC8 | TC-024745 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS5_TC9 | TC-024746 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS5_TC10 | TC-024747 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS5_TC11 | TC-024748 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS5_TC12 | TC-024749 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS5_TC13 | TC-024750 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS5_TC14 | TC-024751 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS5_TC15 | TC-024752 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS5_TC16 | TC-024753 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS5_TC17 | TC-024754 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS5_TC18 | TC-024755 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR93_TS5_TC19 | TC-024756 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS5_TC20 | TC-024757 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS5_TC21 | TC-024758 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS5_TC22 | TC-024761 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS5_TC23 | TC-024762 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS5_TC24 | TC-024764 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR93_TS6 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS6_TC1 | TC-024765 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS6_TC2 | TC-024766 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS6_TC3 | TC-024768 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS6_TC4 | TC-024769 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS6_TC5 | TC-024770 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS6_TC6 | TC-024772 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS6_TC7 | TC-024773 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS6_TC8 | TC-024777 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS6_TC9 | TC-024778 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS6_TC10 | TC-024779 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS6_TC11 | TC-024780 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS6_TC12 | TC-024781 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS6_TC13 | TC-024782 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS6_TC14 | TC-024783 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS6_TC15 | TC-024784 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS6_TC16 | TC-024785 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS6_TC17 | TC-024786 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR93_TS6_TC18 | TC-024787 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS6_TC19 | TC-024788 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS6_TC20 | TC-024789 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS6_TC21 | TC-024792 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS6_TC22 | TC-024793 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS6_TC23 | TC-024795 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR93_TS7 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS7_TC1 | TC-024796 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS7_TC2 | TC-024797 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS7_TC3 | TC-024799 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS7_TC4 | TC-024800 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS7_TC5 | TC-024801 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS7_TC6 | TC-024803 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS7_TC7 | TC-024804 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS7_TC8 | TC-024808 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS7_TC9 | TC-024809 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS7_TC10 | TC-024810 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS7_TC11 | TC-024811 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS7_TC12 | TC-024812 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS7_TC13 | TC-024813 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS7_TC14 | TC-024814 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS7_TC15 | TC-024815 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS7_TC16 | TC-024816 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS7_TC17 | TC-024817 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS7_TC18 | TC-024818 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR93_TS7_TC19 | TC-024819 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS7_TC20 | TC-024820 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS7_TC21 | TC-024821 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS7_TC22 | TC-024824 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS7_TC23 | TC-024825 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS7_TC24 | TC-024827 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR93_TS8 BUYPASS ATL105 Alliance Data Systems Proprietary Mail/Phone Purchase – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS8_TC1 | TC-024828 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase → approved (to confirm) (support to confirm) | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS8_TC2 | TC-024829 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS8_TC3 | TC-024830 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal → approved (support to confirm) | valid_flow | 6 -> C | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS8_TC4 | TC-024831 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Time-out Reversal → approved (support to confirm) | valid_flow | 6 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS8_TC5 | TC-024832 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 6 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS8_TC6 | TC-024833 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal, then Mail/Phone Purchase (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 6 -> Z -> 6 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS8_TC7 | TC-024834 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 6 -> C -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS8_TC8 | TC-024835 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 6 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS8_TC9 | TC-024836 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 6 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS8_TC10 | TC-024837 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS8_TC11 | TC-024838 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) (support to confirm) | response_check | 6 | 1: not stated by the spec (FLAG) | pending_sme |

### BR93_TS9 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – EMV Contact Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS9_TC1 | TC-024839 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR93_TS9_TC2 | TC-024840 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) [Card Type 056] | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR93_TS9_TC3 | TC-024841 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR93_TS9_TC4 | TC-024842 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR93_TS9_TC5 | TC-024843 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR93_TS9_TC6 | TC-024844 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR93_TS9_TC7 | TC-024845 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR93_TS9_TC8 | TC-024846 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR93_TS9_TC9 | TC-024847 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR93_TS9_TC10 | TC-024848 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR93_TS9_TC11 | TC-024849 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR93_TS9_TC12 | TC-024850 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved | pairwise | 3 | 1: 2 (ASSERT) | pending_sme |
| BR93_TS9_TC13 | TC-024851 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR93_TS10 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – EMV Contactless Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS10_TC1 | TC-024853 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR93_TS10_TC2 | TC-024854 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) [Card Type 056] | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR93_TS10_TC3 | TC-024855 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR93_TS10_TC4 | TC-024856 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR93_TS10_TC5 | TC-024857 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR93_TS10_TC6 | TC-024858 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR93_TS10_TC7 | TC-024859 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR93_TS10_TC8 | TC-024860 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR93_TS10_TC9 | TC-024861 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR93_TS10_TC10 | TC-024862 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR93_TS10_TC11 | TC-024863 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR93_TS10_TC12 | TC-024864 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved | pairwise | 3 | 1: 2 (ASSERT) | pending_sme |
| BR93_TS10_TC13 | TC-024865 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR93_TS11 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS11_TC1 | TC-024867 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR93_TS11_TC2 | TC-024868 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 056] | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR93_TS11_TC3 | TC-024869 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR93_TS11_TC4 | TC-024870 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR93_TS11_TC5 | TC-024871 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR93_TS11_TC6 | TC-024872 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR93_TS11_TC7 | TC-024873 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR93_TS11_TC8 | TC-024874 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR93_TS11_TC9 | TC-024875 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR93_TS11_TC10 | TC-024876 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR93_TS12 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS12_TC1 | TC-024878 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS12_TC2 | TC-024879 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS12_TC3 | TC-024880 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS12_TC4 | TC-024881 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS12_TC5 | TC-024882 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS12_TC6 | TC-024883 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS12_TC7 | TC-024884 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS12_TC8 | TC-024885 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS12_TC9 | TC-024886 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS12_TC10 | TC-024887 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS12_TC11 | TC-024888 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR93_TS13 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS13_TC1 | TC-024889 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS13_TC2 | TC-024890 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS13_TC3 | TC-024891 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS13_TC4 | TC-024892 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS13_TC5 | TC-024893 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS13_TC6 | TC-024894 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS13_TC7 | TC-024895 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS13_TC8 | TC-024896 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS13_TC9 | TC-024897 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS13_TC10 | TC-024898 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS13_TC11 | TC-024899 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR93_TS14 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS14_TC1 | TC-024900 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS14_TC2 | TC-024901 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS14_TC3 | TC-024902 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS14_TC4 | TC-024903 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS14_TC5 | TC-024904 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS14_TC6 | TC-024905 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS14_TC7 | TC-024906 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS14_TC8 | TC-024907 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS14_TC9 | TC-024908 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS14_TC10 | TC-024909 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS14_TC11 | TC-024910 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR93_TS15 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS15_TC1 | TC-024911 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS15_TC2 | TC-024912 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS15_TC3 | TC-024913 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS15_TC4 | TC-024914 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS15_TC5 | TC-024915 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS15_TC6 | TC-024916 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS15_TC7 | TC-024917 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS15_TC8 | TC-024918 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS15_TC9 | TC-024919 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS15_TC10 | TC-024920 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS15_TC11 | TC-024921 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR93_TS16 BUYPASS ATL105 Alliance Data Systems Proprietary Mail/Phone Authorization Only – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS16_TC1 | TC-024922 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only → approved (to confirm) (support to confirm) | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS16_TC2 | TC-024923 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS16_TC3 | TC-024924 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase → approved (support to confirm) | valid_flow | B -> 6 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS16_TC4 | TC-024925 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | B -> 6 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS16_TC5 | TC-024926 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | B -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS16_TC6 | TC-024927 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase (card issuer declines) → declined (support to confirm) | response_check | B -> 6 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS16_TC7 | TC-024928 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS16_TC8 | TC-024929 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) (support to confirm) | response_check | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS16_TC9 | TC-024930 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) (support to confirm) | single_rule_broken | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS16_TC10 | TC-024931 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) (support to confirm) | single_rule_broken | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS16_TC11 | TC-024932 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 02 (Magnetic Stripe, not supported) → declined (to confirm) (support to confirm) | single_rule_broken | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS16_TC12 | TC-024933 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 91 (Contactless Magnetic Stripe, not supported) → declined (to confirm) (support to confirm) | single_rule_broken | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS16_TC13 | TC-024934 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 79 (Chip Fallback, not supported) → declined (to confirm) (support to confirm) | single_rule_broken | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS16_TC14 | TC-024935 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 82 (Contactless Mobile Commerce Device, not supported) → declined (to confirm) (support to confirm) | single_rule_broken | B | 1: not stated by the spec (FLAG) | pending_sme |

### BR93_TS17 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – EMV Contact Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS17_TC1 | TC-025003 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field Account Number omitted → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR93_TS17_TC2 | TC-025007 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Merchandise Return Approval Number contains a character outside its character type (AN) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR93_TS17_TC3 | TC-025004 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Merchandise Return EMV Card Sequence Number value not in its documented valid values → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR93_TS17_TC4 | TC-024936 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR93_TS17_TC5 | TC-024937 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) [Card Type 056] | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR93_TS17_TC6 | TC-024938 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR93_TS17_TC7 | TC-024939 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR93_TS17_TC8 | TC-024940 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR93_TS17_TC9 | TC-024941 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm) | pairwise | 7 | 1: 0 (FLAG) | pending_sme |

### BR93_TS18 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – EMV Contactless Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS18_TC1 | TC-024943 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR93_TS18_TC2 | TC-024944 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) [Card Type 056] | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR93_TS18_TC3 | TC-024945 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR93_TS18_TC4 | TC-024946 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR93_TS18_TC5 | TC-024947 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR93_TS18_TC6 | TC-024948 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm) | pairwise | 7 | 1: 0 (FLAG) | pending_sme |

### BR93_TS19 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS19_TC1 | TC-024950 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR93_TS19_TC2 | TC-024951 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 056] | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR93_TS19_TC3 | TC-024952 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR93_TS19_TC4 | TC-024953 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR93_TS19_TC5 | TC-024954 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR93_TS20 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS20_TC1 | TC-024956 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS20_TC2 | TC-024957 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS20_TC3 | TC-024958 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS20_TC4 | TC-024959 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS20_TC5 | TC-024960 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS20_TC6 | TC-024961 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR93_TS21 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS21_TC1 | TC-024962 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS21_TC2 | TC-024963 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS21_TC3 | TC-024964 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS21_TC4 | TC-024965 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS21_TC5 | TC-024966 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS21_TC6 | TC-024967 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR93_TS22 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS22_TC1 | TC-024968 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS22_TC2 | TC-024969 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS22_TC3 | TC-024970 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS22_TC4 | TC-024971 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS22_TC5 | TC-024972 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS22_TC6 | TC-024973 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR93_TS23 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS23_TC1 | TC-024974 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS23_TC2 | TC-024975 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 056] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS23_TC3 | TC-024976 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS23_TC4 | TC-024977 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR93_TS23_TC5 | TC-024978 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS23_TC6 | TC-024979 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR93_TS24 BUYPASS ATL105 Alliance Data Systems Proprietary Account Verification – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS24_TC1 | TC-024980 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Account Verification → approved (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS24_TC2 | TC-024981 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Account Verification → approved [Card Type 056] (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS24_TC3 | TC-024982 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | A -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS24_TC4 | TC-024983 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Account Verification (card issuer declines) → declined (support to confirm) | response_check | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS24_TC5 | TC-024984 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Account Verification sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) (support to confirm) | single_rule_broken | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS24_TC6 | TC-024985 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Magnetic Stripe Account Verification sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) (support to confirm) | single_rule_broken | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR93_TS25 BUYPASS ATL105 Alliance Data Systems Proprietary Account Verification – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS25_TC1 | TC-024986 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Account Verification → approved (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS25_TC2 | TC-024987 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Account Verification → approved [Card Type 056] (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS25_TC3 | TC-024988 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | A -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS25_TC4 | TC-024989 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Magnetic Stripe Account Verification (card issuer declines) → declined (support to confirm) | response_check | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR93_TS26 BUYPASS ATL105 Alliance Data Systems Proprietary Account Verification – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS26_TC1 | TC-024990 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Account Verification → approved (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS26_TC2 | TC-024991 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Account Verification → approved [Card Type 056] (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS26_TC3 | TC-024992 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | A -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS26_TC4 | TC-024993 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Manual / Keyed Account Verification (card issuer declines) → declined (support to confirm) | response_check | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR93_TS27 BUYPASS ATL105 Alliance Data Systems Proprietary Account Verification – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS27_TC1 | TC-024994 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Account Verification → approved (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS27_TC2 | TC-024995 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Account Verification → approved [Card Type 056] (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS27_TC3 | TC-024996 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | A -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS27_TC4 | TC-024997 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Chip Fallback Account Verification (card issuer declines) → declined (support to confirm) | response_check | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR93_TS28 BUYPASS ATL105 Alliance Data Systems Proprietary Account Verification – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS28_TC1 | TC-024998 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification → approved (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS28_TC2 | TC-024999 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification → approved [Card Type 056] (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR93_TS28_TC3 | TC-025000 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | A -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR93_TS28_TC4 | TC-025001 | BUYPASS ATL105 Alliance Data Systems Proprietary MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification (card issuer declines) → declined (support to confirm) | response_check | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR93_TS83 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – EMV Contact Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR93_TS83_TC1 | TC-025008 | BUYPASS ATL105 Alliance Data Systems Proprietary SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Payment Tender Type sent empty → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |

## Scenarios without test cases

- BR93_TS29 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – EMV Contact Chip
- BR93_TS30 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – EMV Contactless Chip
- BR93_TS31 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Magnetic Stripe
- BR93_TS32 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Contactless Magnetic Stripe
- BR93_TS33 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Manual / Keyed
- BR93_TS34 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Chip Fallback
- BR93_TS35 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Contactless Mobile Commerce Device
- BR93_TS36 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – EMV Contact Chip
- BR93_TS37 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – EMV Contactless Chip
- BR93_TS38 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Magnetic Stripe
- BR93_TS39 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Contactless Magnetic Stripe
- BR93_TS40 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Manual / Keyed
- BR93_TS41 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Chip Fallback
- BR93_TS42 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Contactless Mobile Commerce Device
- BR93_TS43 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – EMV Contact Chip
- BR93_TS44 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – EMV Contactless Chip
- BR93_TS45 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Magnetic Stripe
- BR93_TS46 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Contactless Magnetic Stripe
- BR93_TS47 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Manual / Keyed
- BR93_TS48 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Chip Fallback
- BR93_TS49 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Contactless Mobile Commerce Device
- BR93_TS50 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – EMV Contact Chip
- BR93_TS51 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – EMV Contactless Chip
- BR93_TS52 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Magnetic Stripe
- BR93_TS53 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Contactless Magnetic Stripe
- BR93_TS54 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Manual / Keyed
- BR93_TS55 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Chip Fallback
- BR93_TS56 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Contactless Mobile Commerce Device
- BR93_TS57 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – EMV Contact Chip
- BR93_TS58 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – EMV Contactless Chip
- BR93_TS59 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Magnetic Stripe
- BR93_TS60 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Contactless Magnetic Stripe
- BR93_TS61 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Manual / Keyed
- BR93_TS62 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Chip Fallback
- BR93_TS63 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Contactless Mobile Commerce Device
- BR93_TS64 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – EMV Contact Chip
- BR93_TS65 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – EMV Contactless Chip
- BR93_TS66 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Magnetic Stripe
- BR93_TS67 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Contactless Magnetic Stripe
- BR93_TS68 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Manual / Keyed
- BR93_TS69 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Chip Fallback
- BR93_TS70 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Contactless Mobile Commerce Device
- BR93_TS71 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – EMV Contact Chip
- BR93_TS72 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – EMV Contactless Chip
- BR93_TS73 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Magnetic Stripe
- BR93_TS74 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Contactless Magnetic Stripe
- BR93_TS75 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Manual / Keyed
- BR93_TS76 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Chip Fallback
- BR93_TS77 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Contactless Mobile Commerce Device
- BR93_TS78 BUYPASS ATL105 Alliance Data Systems Proprietary Account Verification – Magnetic Stripe
- BR93_TS79 BUYPASS ATL105 Alliance Data Systems Proprietary Account Verification – Contactless Magnetic Stripe
- BR93_TS80 BUYPASS ATL105 Alliance Data Systems Proprietary Account Verification – Manual / Keyed
- BR93_TS81 BUYPASS ATL105 Alliance Data Systems Proprietary Account Verification – Chip Fallback
- BR93_TS82 BUYPASS ATL105 Alliance Data Systems Proprietary Account Verification – Contactless Mobile Commerce Device
- BR93_TS84 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – EMV Contactless Chip
- BR93_TS85 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Magnetic Stripe
- BR93_TS86 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Contactless Magnetic Stripe
- BR93_TS87 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Manual / Keyed
- BR93_TS88 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Chip Fallback
- BR93_TS89 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Contactless Mobile Commerce Device
- BR93_TS90 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – EMV Contact Chip
- BR93_TS91 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – EMV Contactless Chip
- BR93_TS92 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Magnetic Stripe
- BR93_TS93 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Contactless Magnetic Stripe
- BR93_TS94 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Manual / Keyed
- BR93_TS95 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Chip Fallback
- BR93_TS96 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Contactless Mobile Commerce Device
- BR93_TS97 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – EMV Contact Chip
- BR93_TS98 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – EMV Contactless Chip
- BR93_TS99 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Magnetic Stripe
- BR93_TS100 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Contactless Magnetic Stripe
- BR93_TS101 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Manual / Keyed
- BR93_TS102 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Chip Fallback
- BR93_TS103 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Contactless Mobile Commerce Device
- BR93_TS104 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – EMV Contact Chip
- BR93_TS105 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – EMV Contactless Chip
- BR93_TS106 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Magnetic Stripe
- BR93_TS107 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Contactless Magnetic Stripe
- BR93_TS108 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Manual / Keyed
- BR93_TS109 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Chip Fallback
- BR93_TS110 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Contactless Mobile Commerce Device
- BR93_TS111 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – EMV Contact Chip
- BR93_TS112 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – EMV Contactless Chip
- BR93_TS113 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Magnetic Stripe
- BR93_TS114 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Contactless Magnetic Stripe
- BR93_TS115 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Manual / Keyed
- BR93_TS116 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Chip Fallback
- BR93_TS117 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Contactless Mobile Commerce Device
- BR93_TS118 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – EMV Contact Chip
- BR93_TS119 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – EMV Contactless Chip
- BR93_TS120 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Magnetic Stripe
- BR93_TS121 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Contactless Magnetic Stripe
- BR93_TS122 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Manual / Keyed
- BR93_TS123 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Chip Fallback
- BR93_TS124 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Contactless Mobile Commerce Device
- BR93_TS125 BUYPASS ATL105 Alliance Data Systems Proprietary Account Verification – Magnetic Stripe
- BR93_TS126 BUYPASS ATL105 Alliance Data Systems Proprietary Account Verification – Contactless Magnetic Stripe
- BR93_TS127 BUYPASS ATL105 Alliance Data Systems Proprietary Account Verification – Manual / Keyed
- BR93_TS128 BUYPASS ATL105 Alliance Data Systems Proprietary Account Verification – Chip Fallback
- BR93_TS129 BUYPASS ATL105 Alliance Data Systems Proprietary Account Verification – Contactless Mobile Commerce Device
- BR93_TS130 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – EMV Contact Chip
- BR93_TS131 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – EMV Contactless Chip
- BR93_TS132 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Magnetic Stripe
- BR93_TS133 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Contactless Magnetic Stripe
- BR93_TS134 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Manual / Keyed
- BR93_TS135 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Chip Fallback
- BR93_TS136 BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – Contactless Mobile Commerce Device
- BR93_TS137 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – EMV Contact Chip
- BR93_TS138 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – EMV Contactless Chip
- BR93_TS139 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Magnetic Stripe
- BR93_TS140 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Contactless Magnetic Stripe
- BR93_TS141 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Manual / Keyed
- BR93_TS142 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Chip Fallback
- BR93_TS143 BUYPASS ATL105 Alliance Data Systems Proprietary Authorization Only – Contactless Mobile Commerce Device
- BR93_TS144 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – EMV Contact Chip
- BR93_TS145 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – EMV Contactless Chip
- BR93_TS146 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Magnetic Stripe
- BR93_TS147 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Contactless Magnetic Stripe
- BR93_TS148 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Manual / Keyed
- BR93_TS149 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Chip Fallback
- BR93_TS150 BUYPASS ATL105 Alliance Data Systems Proprietary Merchandise Return – Contactless Mobile Commerce Device
- BR93_TS151 BUYPASS ATL105 Alliance Data Systems Proprietary Account Verification – Magnetic Stripe
- BR93_TS152 BUYPASS ATL105 Alliance Data Systems Proprietary Account Verification – Contactless Magnetic Stripe
- BR93_TS153 BUYPASS ATL105 Alliance Data Systems Proprietary Account Verification – Manual / Keyed
- BR93_TS154 BUYPASS ATL105 Alliance Data Systems Proprietary Account Verification – Chip Fallback
- BR93_TS155 BUYPASS ATL105 Alliance Data Systems Proprietary Account Verification – Contactless Mobile Commerce Device

## Planned but not generated

- BR93_TS1 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR93_TS1 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR93_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 74 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS2 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR93_TS2 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR93_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 75 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS3 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR93_TS3 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR93_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 73 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS4 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR93_TS4 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR93_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 78 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS5 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR93_TS5 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR93_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 78 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS6 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR93_TS6 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR93_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 78 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS7 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR93_TS7 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR93_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 79 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS8 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_PURCHASE
- BR93_TS8 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_PURCHASE
- BR93_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 133 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 131 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 131 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 134 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 134 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 134 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 134 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 134 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS16 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_AUTH_ONLY
- BR93_TS16 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_AUTH_ONLY
- BR93_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 131 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS17 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR93_TS17 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR93_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 137 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS18 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR93_TS18 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR93_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 137 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS19 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR93_TS19 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR93_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 137 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS20 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR93_TS20 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR93_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 138 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS21 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR93_TS21 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR93_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 138 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS22 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR93_TS22 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR93_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 138 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS23 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR93_TS23 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR93_TS23 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS23 : TEMPLATE_NOT_FOR_SCENARIO: 138 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS24 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR93_TS24 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR93_TS24 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS24 : TEMPLATE_NOT_FOR_SCENARIO: 138 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS25 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR93_TS25 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR93_TS25 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS25 : TEMPLATE_NOT_FOR_SCENARIO: 140 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS26 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR93_TS26 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR93_TS26 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS26 : TEMPLATE_NOT_FOR_SCENARIO: 140 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS27 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR93_TS27 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR93_TS27 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS27 : TEMPLATE_NOT_FOR_SCENARIO: 140 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS28 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR93_TS28 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR93_TS28 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS28 : TEMPLATE_NOT_FOR_SCENARIO: 140 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS29 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS29 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS29 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS29 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS30 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS30 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS30 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS30 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS31 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS31 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS31 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS31 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS32 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS32 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS32 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS32 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS33 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS33 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS33 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS33 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS34 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS34 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS34 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS34 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS35 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS35 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS35 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS35 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS36 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS36 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS36 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS36 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS37 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS37 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS37 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS37 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS38 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS38 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS38 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS38 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS39 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS39 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS39 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS39 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS40 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS40 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS40 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS40 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS41 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS41 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS41 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS41 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS42 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS42 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR93_TS42 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS42 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS43 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS43 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS43 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS43 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS44 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS44 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS44 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS44 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS45 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS45 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS45 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS45 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS46 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS46 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS46 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS46 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS47 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS47 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS47 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS47 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS48 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS48 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS48 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS48 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS49 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS49 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS49 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS49 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS50 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS50 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS50 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS50 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS51 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS51 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS51 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS51 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS52 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS52 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS52 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS52 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS53 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS53 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS53 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS53 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS54 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS54 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS54 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS54 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS55 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS55 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS55 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS55 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS56 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS56 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR93_TS56 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS56 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS83 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS83 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS83 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS83 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS84 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS84 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS84 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS84 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS85 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS85 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS85 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS85 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS86 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS86 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS86 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS86 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS87 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS87 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS87 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS87 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS88 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS88 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS88 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS88 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS89 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS89 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS89 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS89 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS90 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS90 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS90 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS90 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS91 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS91 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS91 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS91 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS92 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS92 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS92 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS92 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS93 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS93 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS93 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS93 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS94 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS94 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS94 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS94 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS95 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS95 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS95 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS95 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS96 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS96 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS96 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS96 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS97 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS97 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS97 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS97 : TEMPLATE_NOT_FOR_SCENARIO: 20 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS98 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS98 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS98 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS98 : TEMPLATE_NOT_FOR_SCENARIO: 20 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS99 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS99 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS99 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS99 : TEMPLATE_NOT_FOR_SCENARIO: 20 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS100 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS100 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS100 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS100 : TEMPLATE_NOT_FOR_SCENARIO: 20 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS101 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS101 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS101 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS101 : TEMPLATE_NOT_FOR_SCENARIO: 20 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS102 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS102 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS102 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS102 : TEMPLATE_NOT_FOR_SCENARIO: 20 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS103 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS103 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR93_TS103 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR93_TS103 : TEMPLATE_NOT_FOR_SCENARIO: 20 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR93_TS57 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS58 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS59 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS60 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS61 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS62 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS63 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS64 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS65 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS66 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS67 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS68 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS69 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS70 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS71 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS72 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS73 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS74 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS75 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS76 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS77 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS78 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS79 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS80 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS81 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS82 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS104 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS105 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS106 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS107 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS108 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS109 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS110 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS111 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS112 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS113 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS114 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS115 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS116 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS117 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS118 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS119 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS120 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS121 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS122 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS123 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS124 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS125 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS126 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS127 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS128 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS129 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS130 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS131 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS132 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS133 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS134 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS135 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS136 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS137 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS138 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS139 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS140 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS141 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS142 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS143 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS144 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS145 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS146 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS147 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS148 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS149 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS150 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS151 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS152 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS153 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS154 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR93_TS155 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

22 of 22 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (48)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-RETURN-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-PURCHASE-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-RETURN-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |

## Validation findings

- T3_entry_lifecycle: TC-024684 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-024685 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-024686 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-024687 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-024689 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-024690 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-024690 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-024690 step 4: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-024691 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-024692 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-024811 step 1: required Segment 123 not populated
- T3_entry_lifecycle: TC-024869 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-024870 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-024870 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-024871 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-024871 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-024872 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-024873 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-024874 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-024876 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-024952 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-024953 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- no_baseline: scenario TS-ATL105-PROPRIETARY-ALLIANCE_DATA_SYSTEMS-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED (BUYPASS ATL105 Alliance Data Systems Proprietary Purchase/Capture – EMV Contact Chip) has test cases but no positive baseline
