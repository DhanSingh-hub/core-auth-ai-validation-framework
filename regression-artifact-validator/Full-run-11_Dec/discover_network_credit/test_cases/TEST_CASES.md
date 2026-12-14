# Test cases - BR5 BUYPASS ATL105 Discover Network Credit

Build `full-atl105-c0771fdc0a`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 231 |
| Test cases | 568 |
| By status | pending_sme: 546, blocked_verification: 16, blocked_no_test_data: 6 |
| By polarity | Positive: 491, Negative: 77 |
| Verification | PASS: 552, REJECT: 16 |
| Verification level | PASS: 496, REJECT: 16, PASS_WITH_ADVISORIES: 56 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 246, ASSERT: 214, INFER: 108 |
| Scenarios with test cases | 48 / 231 |
| Validation | 44 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 105 |
| decision_table Decision table | 81 |
| valid_flow Valid flow | 168 |
| fault_recovery Fault / recovery | 12 |
| idempotency_retry Idempotency / duplicate / retry | 8 |
| running_total Running total / state | 84 |
| response_check Response / oracle check | 72 |
| issuer_outcome Issuer outcome | 1 |
| invalid_transition Invalid state transition | 15 |
| pairwise Interaction (pairwise) | 8 |
| single_rule_broken Single rule broken | 14 |

## BR5 BUYPASS ATL105 Discover Network Credit


### BR5_TS1 BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS1_TC1 | TC-003369 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined | single_rule_broken | EMV Financial Transaction Request | 1 (FLAG) | pending_sme |
| BR5_TS1_TC2 | TC-002695 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR5_TS1_TC3 | TC-002697 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS1_TC4 | TC-002698 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS1_TC5 | TC-002699 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS1_TC6 | TC-002700 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS1_TC7 | TC-002702 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS1_TC8 | TC-002703 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS1_TC9 | TC-002709 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR5_TS1_TC10 | TC-002710 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cof = initial → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS1_TC11 | TC-002711 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS1_TC12 | TC-002712 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS1_TC13 | TC-002713 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR5_TS1_TC14 | TC-002714 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR5_TS1_TC15 | TC-002715 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides | decision_table | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR5_TS1_TC16 | TC-002717 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with special payment = I → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR5_TS1_TC17 | TC-002718 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with special payment = R → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR5_TS1_TC18 | TC-002719 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS1_TC19 | TC-002720 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS1_TC20 | TC-002721 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS1_TC21 | TC-002722 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS1_TC22 | TC-002723 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS1_TC23 | TC-002724 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS1_TC24 | TC-002725 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS1_TC25 | TC-002726 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR5_TS1_TC26 | TC-002727 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS1_TC27 | TC-002728 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS1_TC28 | TC-002729 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS1_TC29 | TC-002731 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR5_TS1_TC30 | TC-002732 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS1_TC31 | TC-002733 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Name Verification Service (NVS) Information, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR5_TS2 BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS2_TC1 | TC-003367 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field Terminal Identifier sent empty → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR5_TS2_TC2 | TC-002737 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR5_TS2_TC3 | TC-002739 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS2_TC4 | TC-002740 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS2_TC5 | TC-002741 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS2_TC6 | TC-002742 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS2_TC7 | TC-002744 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS2_TC8 | TC-002745 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS2_TC9 | TC-002751 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR5_TS2_TC10 | TC-002752 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cof = initial → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS2_TC11 | TC-002753 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS2_TC12 | TC-002754 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS2_TC13 | TC-002755 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR5_TS2_TC14 | TC-002756 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR5_TS2_TC15 | TC-002758 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with special payment = I → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR5_TS2_TC16 | TC-002759 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with special payment = R → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR5_TS2_TC17 | TC-002760 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS2_TC18 | TC-002761 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS2_TC19 | TC-002762 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS2_TC20 | TC-002763 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS2_TC21 | TC-002764 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS2_TC22 | TC-002765 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS2_TC23 | TC-002766 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS2_TC24 | TC-002767 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR5_TS2_TC25 | TC-002768 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS2_TC26 | TC-002769 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS2_TC27 | TC-002770 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS2_TC28 | TC-002772 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR5_TS2_TC29 | TC-002773 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS2_TC30 | TC-002774 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Name Verification Service (NVS) Information, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR5_TS3 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS3_TC1 | TC-002778 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR5_TS3_TC2 | TC-002780 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS3_TC3 | TC-002781 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS3_TC4 | TC-002782 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS3_TC5 | TC-002783 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS3_TC6 | TC-002785 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS3_TC7 | TC-002786 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS3_TC8 | TC-002792 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR5_TS3_TC9 | TC-002793 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR5_TS3_TC10 | TC-002794 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cof = initial → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS3_TC11 | TC-002795 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS3_TC12 | TC-002796 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS3_TC13 | TC-002797 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR5_TS3_TC14 | TC-002798 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR5_TS3_TC15 | TC-002799 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with special payment = I → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR5_TS3_TC16 | TC-002800 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with special payment = R → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR5_TS3_TC17 | TC-002801 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS3_TC18 | TC-002802 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | pending_sme |
| BR5_TS3_TC19 | TC-002803 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS3_TC20 | TC-002804 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS3_TC21 | TC-002805 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS3_TC22 | TC-002806 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS3_TC23 | TC-002807 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS3_TC24 | TC-002808 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS3_TC25 | TC-002809 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS3_TC26 | TC-002810 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR5_TS3_TC27 | TC-002811 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS3_TC28 | TC-002812 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS3_TC29 | TC-002813 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS3_TC30 | TC-002815 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR5_TS3_TC31 | TC-002816 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS3_TC32 | TC-002817 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Name Verification Service (NVS) Information, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS3_TC33 | TC-002821 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true, issuer returns A (Addre ss & 5-digit ZIP match) → issuer_decides | issuer_outcome | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR5_TS3_TC34 | TC-002831 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR5_TS4 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS4_TC1 | TC-002832 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR5_TS4_TC2 | TC-002834 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS4_TC3 | TC-002835 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS4_TC4 | TC-002836 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS4_TC5 | TC-002837 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS4_TC6 | TC-002839 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS4_TC7 | TC-002840 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS4_TC8 | TC-002846 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR5_TS4_TC9 | TC-002847 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cof = initial → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS4_TC10 | TC-002848 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS4_TC11 | TC-002849 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS4_TC12 | TC-002850 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR5_TS4_TC13 | TC-002851 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR5_TS4_TC14 | TC-002852 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with special payment = I → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR5_TS4_TC15 | TC-002853 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with special payment = R → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR5_TS4_TC16 | TC-002854 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS4_TC17 | TC-002855 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS4_TC18 | TC-002856 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS4_TC19 | TC-002857 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS4_TC20 | TC-002858 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS4_TC21 | TC-002859 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS4_TC22 | TC-002860 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS4_TC23 | TC-002861 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR5_TS4_TC24 | TC-002862 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS4_TC25 | TC-002863 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS4_TC26 | TC-002864 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS4_TC27 | TC-002866 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR5_TS4_TC28 | TC-002867 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS4_TC29 | TC-002868 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Name Verification Service (NVS) Information, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR5_TS5 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS5_TC1 | TC-002872 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR5_TS5_TC2 | TC-002874 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS5_TC3 | TC-002875 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS5_TC4 | TC-002876 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS5_TC5 | TC-002877 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS5_TC6 | TC-002879 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS5_TC7 | TC-002880 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS5_TC8 | TC-002886 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR5_TS5_TC9 | TC-002887 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cof = initial → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS5_TC10 | TC-002888 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS5_TC11 | TC-002889 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS5_TC12 | TC-002890 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR5_TS5_TC13 | TC-002891 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR5_TS5_TC14 | TC-002892 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with special payment = I → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR5_TS5_TC15 | TC-002893 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with special payment = R → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR5_TS5_TC16 | TC-002894 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS5_TC17 | TC-002895 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS5_TC18 | TC-002896 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS5_TC19 | TC-002897 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS5_TC20 | TC-002898 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS5_TC21 | TC-002899 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS5_TC22 | TC-002900 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS5_TC23 | TC-002901 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR5_TS5_TC24 | TC-002902 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS5_TC25 | TC-002903 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS5_TC26 | TC-002904 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS5_TC27 | TC-002906 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR5_TS5_TC28 | TC-002907 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS5_TC29 | TC-002908 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Name Verification Service (NVS) Information, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR5_TS6 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS6_TC1 | TC-002912 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR5_TS6_TC2 | TC-002914 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS6_TC3 | TC-002915 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS6_TC4 | TC-002916 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS6_TC5 | TC-002917 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS6_TC6 | TC-002919 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS6_TC7 | TC-002920 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS6_TC8 | TC-002926 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR5_TS6_TC9 | TC-002927 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with cof = initial → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS6_TC10 | TC-002928 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS6_TC11 | TC-002929 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS6_TC12 | TC-002930 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR5_TS6_TC13 | TC-002931 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR5_TS6_TC14 | TC-002932 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with special payment = I → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR5_TS6_TC15 | TC-002933 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with special payment = R → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR5_TS6_TC16 | TC-002934 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS6_TC17 | TC-002935 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS6_TC18 | TC-002936 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS6_TC19 | TC-002937 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS6_TC20 | TC-002938 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS6_TC21 | TC-002939 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS6_TC22 | TC-002940 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS6_TC23 | TC-002941 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR5_TS6_TC24 | TC-002942 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS6_TC25 | TC-002943 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS6_TC26 | TC-002944 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS6_TC27 | TC-002946 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR5_TS6_TC28 | TC-002947 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS6_TC29 | TC-002948 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Name Verification Service (NVS) Information, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR5_TS7 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File (valid_conditional)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS7_TC1 | TC-002952 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR5_TS7_TC2 | TC-002954 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS7_TC3 | TC-002955 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS7_TC4 | TC-002956 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS7_TC5 | TC-002957 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS7_TC6 | TC-002959 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS7_TC7 | TC-002960 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS7_TC8 | TC-002966 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR5_TS7_TC9 | TC-002967 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS7_TC10 | TC-002968 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS7_TC11 | TC-002969 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR5_TS7_TC12 | TC-002970 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR5_TS7_TC13 | TC-002971 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture with special payment = I → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR5_TS7_TC14 | TC-002972 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture with special payment = R → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR5_TS7_TC15 | TC-002973 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS7_TC16 | TC-002974 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS7_TC17 | TC-002975 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS7_TC18 | TC-002976 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS7_TC19 | TC-002977 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS7_TC20 | TC-002978 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS7_TC21 | TC-002979 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS7_TC22 | TC-002980 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR5_TS7_TC23 | TC-002981 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS7_TC24 | TC-002982 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS7_TC25 | TC-002983 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS7_TC26 | TC-002985 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR5_TS7_TC27 | TC-002986 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS7_TC28 | TC-002987 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture with Name Verification Service (NVS) Information, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR5_TS7_TC29 | TC-002989 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Purchase/Capture sending initiation = M (MCX Reference Number returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR5_TS8 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS8_TC1 | TC-002992 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR5_TS8_TC2 | TC-002994 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR5_TS8_TC3 | TC-002995 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR5_TS8_TC4 | TC-002996 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR5_TS8_TC5 | TC-002997 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR5_TS8_TC6 | TC-002999 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR5_TS8_TC7 | TC-003000 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR5_TS8_TC8 | TC-003006 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR5_TS8_TC9 | TC-003007 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cof = initial → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR5_TS8_TC10 | TC-003008 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR5_TS8_TC11 | TC-003009 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR5_TS8_TC12 | TC-003010 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvv2 = mismatch → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR5_TS8_TC13 | TC-003011 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvv2 = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR5_TS8_TC14 | TC-003012 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR5_TS8_TC15 | TC-003013 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with special payment = I → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR5_TS8_TC16 | TC-003014 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with special payment = R → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR5_TS8_TC17 | TC-003015 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR5_TS8_TC18 | TC-003016 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR5_TS8_TC19 | TC-003017 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR5_TS8_TC20 | TC-003018 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR5_TS8_TC21 | TC-003019 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR5_TS8_TC22 | TC-003020 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR5_TS8_TC23 | TC-003021 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR5_TS8_TC24 | TC-003022 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR5_TS8_TC25 | TC-003023 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR5_TS8_TC26 | TC-003024 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR5_TS8_TC27 | TC-003025 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR5_TS8_TC28 | TC-003027 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR5_TS8_TC29 | TC-003028 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR5_TS8_TC30 | TC-003029 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Name Verification Service (NVS) Information, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR5_TS9 BUYPASS ATL105 Discover Network Credit Mail/Phone Purchase – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS9_TC1 | TC-003033 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase → approved (to confirm) | happy_path | 6 | 1: 0 (FLAG) | pending_sme |
| BR5_TS9_TC2 | TC-003034 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal → approved | valid_flow | 6 -> C | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS9_TC3 | TC-003035 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Time-out Reversal → approved | valid_flow | 6 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS9_TC4 | TC-003036 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal → approved | fault_recovery | 6 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS9_TC5 | TC-003037 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal, then Mail/Phone Purchase (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 6 -> Z -> 6 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR5_TS9_TC6 | TC-003038 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> C -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS9_TC7 | TC-003039 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS9_TC8 | TC-003040 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS9_TC9 | TC-003041 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (card issuer declines) → declined (to confirm) | response_check | 6 | 1: 1 (FLAG) | pending_sme |
| BR5_TS9_TC10 | TC-003042 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) | response_check | 6 | 1: 4 (FLAG) | pending_sme |

### BR5_TS10 BUYPASS ATL105 Discover Network Credit Mail/Phone Purchase – Credential on File (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS10_TC1 | TC-003043 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase → approved (to confirm) | happy_path | 6 | 1: 0 (FLAG) | pending_sme |
| BR5_TS10_TC2 | TC-003044 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal → approved | valid_flow | 6 -> C | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS10_TC3 | TC-003045 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Time-out Reversal → approved | valid_flow | 6 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS10_TC4 | TC-003046 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal → approved | fault_recovery | 6 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS10_TC5 | TC-003047 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal, then Mail/Phone Purchase (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 6 -> Z -> 6 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR5_TS10_TC6 | TC-003048 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> C -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS10_TC7 | TC-003049 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS10_TC8 | TC-003050 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS10_TC9 | TC-003051 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (card issuer declines) → declined (to confirm) | response_check | 6 | 1: 1 (FLAG) | pending_sme |
| BR5_TS10_TC10 | TC-003052 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) | response_check | 6 | 1: 4 (FLAG) | pending_sme |

### BR5_TS11 BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS11_TC1 | TC-003053 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR5_TS11_TC2 | TC-003054 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR5_TS11_TC3 | TC-003055 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR5_TS11_TC4 | TC-003056 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS11_TC5 | TC-003057 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR5_TS11_TC6 | TC-003058 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR5_TS11_TC7 | TC-003059 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS11_TC8 | TC-003060 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS11_TC9 | TC-003061 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR5_TS11_TC10 | TC-003062 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR5_TS11_TC11 | TC-003063 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS11_TC12 | TC-003064 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS11_TC13 | TC-003065 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR5_TS11_TC14 | TC-003066 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS11_TC15 | TC-003067 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS11_TC16 | TC-003068 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS11_TC17 | TC-003069 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved | pairwise | 3 | 1: 2 (ASSERT) | pending_sme |
| BR5_TS11_TC18 | TC-003070 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR5_TS11_TC19 | TC-003071 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR5_TS12 BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS12_TC1 | TC-003364 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only Required field Account Number omitted → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR5_TS12_TC2 | TC-003370 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only Approval Number contains a character outside its character type (AN) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR5_TS12_TC3 | TC-003072 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR5_TS12_TC4 | TC-003073 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR5_TS12_TC5 | TC-003074 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR5_TS12_TC6 | TC-003075 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS12_TC7 | TC-003076 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR5_TS12_TC8 | TC-003077 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR5_TS12_TC9 | TC-003078 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS12_TC10 | TC-003079 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS12_TC11 | TC-003080 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR5_TS12_TC12 | TC-003081 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR5_TS12_TC13 | TC-003082 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS12_TC14 | TC-003083 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS12_TC15 | TC-003084 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR5_TS12_TC16 | TC-003085 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS12_TC17 | TC-003086 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS12_TC18 | TC-003087 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS12_TC19 | TC-003088 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved | pairwise | 3 | 1: 2 (ASSERT) | pending_sme |
| BR5_TS12_TC20 | TC-003089 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR5_TS12_TC21 | TC-003090 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR5_TS13 BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS13_TC1 | TC-003091 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR5_TS13_TC2 | TC-003092 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR5_TS13_TC3 | TC-003093 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR5_TS13_TC4 | TC-003094 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS13_TC5 | TC-003095 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR5_TS13_TC6 | TC-003096 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR5_TS13_TC7 | TC-003097 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS13_TC8 | TC-003098 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS13_TC9 | TC-003099 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR5_TS13_TC10 | TC-003100 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR5_TS13_TC11 | TC-003101 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR5_TS13_TC12 | TC-003102 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS13_TC13 | TC-003103 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS13_TC14 | TC-003104 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS13_TC15 | TC-003105 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR5_TS13_TC16 | TC-003106 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR5_TS14 BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS14_TC1 | TC-003107 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR5_TS14_TC2 | TC-003108 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR5_TS14_TC3 | TC-003109 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR5_TS14_TC4 | TC-003110 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS14_TC5 | TC-003111 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR5_TS14_TC6 | TC-003112 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR5_TS14_TC7 | TC-003113 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS14_TC8 | TC-003114 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS14_TC9 | TC-003115 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR5_TS14_TC10 | TC-003116 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR5_TS14_TC11 | TC-003117 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR5_TS14_TC12 | TC-003118 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS14_TC13 | TC-003119 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS14_TC14 | TC-003120 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS14_TC15 | TC-003121 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR5_TS14_TC16 | TC-003122 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR5_TS15 BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS15_TC1 | TC-003123 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR5_TS15_TC2 | TC-003124 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR5_TS15_TC3 | TC-003125 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR5_TS15_TC4 | TC-003126 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS15_TC5 | TC-003127 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR5_TS15_TC6 | TC-003128 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR5_TS15_TC7 | TC-003129 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS15_TC8 | TC-003130 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS15_TC9 | TC-003131 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR5_TS15_TC10 | TC-003132 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR5_TS15_TC11 | TC-003133 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR5_TS15_TC12 | TC-003134 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS15_TC13 | TC-003135 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS15_TC14 | TC-003136 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS15_TC15 | TC-003137 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR5_TS15_TC16 | TC-003138 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR5_TS16 BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS16_TC1 | TC-003139 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR5_TS16_TC2 | TC-003140 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR5_TS16_TC3 | TC-003141 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR5_TS16_TC4 | TC-003142 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS16_TC5 | TC-003143 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR5_TS16_TC6 | TC-003144 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR5_TS16_TC7 | TC-003145 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS16_TC8 | TC-003146 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS16_TC9 | TC-003147 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR5_TS16_TC10 | TC-003148 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR5_TS16_TC11 | TC-003149 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR5_TS16_TC12 | TC-003150 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS16_TC13 | TC-003151 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS16_TC14 | TC-003152 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS16_TC15 | TC-003153 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR5_TS16_TC16 | TC-003154 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR5_TS17 BUYPASS ATL105 Discover Network Credit Authorization Only – Credential on File (valid_conditional)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS17_TC1 | TC-003155 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR5_TS17_TC2 | TC-003156 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR5_TS17_TC3 | TC-003157 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR5_TS17_TC4 | TC-003158 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS17_TC5 | TC-003159 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR5_TS17_TC6 | TC-003160 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR5_TS17_TC7 | TC-003161 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS17_TC8 | TC-003162 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS17_TC9 | TC-003163 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR5_TS17_TC10 | TC-003164 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR5_TS17_TC11 | TC-003165 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR5_TS17_TC12 | TC-003166 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS17_TC13 | TC-003167 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS17_TC14 | TC-003168 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS17_TC15 | TC-003169 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR5_TS17_TC16 | TC-003170 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR5_TS18 BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS18_TC1 | TC-003171 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR5_TS18_TC2 | TC-003172 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR5_TS18_TC3 | TC-003173 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR5_TS18_TC4 | TC-003174 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR5_TS18_TC5 | TC-003175 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR5_TS18_TC6 | TC-003176 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR5_TS18_TC7 | TC-003177 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR5_TS18_TC8 | TC-003178 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR5_TS18_TC9 | TC-003179 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR5_TS18_TC10 | TC-003180 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 3 -> 3 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR5_TS18_TC11 | TC-003181 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR5_TS18_TC12 | TC-003182 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR5_TS18_TC13 | TC-003183 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR5_TS18_TC14 | TC-003184 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR5_TS18_TC15 | TC-003185 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR5_TS18_TC16 | TC-003186 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR5_TS19 BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS19_TC1 | TC-003187 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only → approved (to confirm) | happy_path | B | 1: 2 (FLAG) | pending_sme |
| BR5_TS19_TC2 | TC-003188 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only with Currency Code Information → approved | happy_path | B | 1: 2 (ASSERT) | pending_sme |
| BR5_TS19_TC3 | TC-003189 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Cancellation → approved | valid_flow | B -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR5_TS19_TC4 | TC-003190 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase → approved | valid_flow | B -> 6 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS19_TC5 | TC-003191 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | B -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR5_TS19_TC6 | TC-003192 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | B -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS19_TC7 | TC-003193 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase, then Totals Request (totals before/after the flow) → approved | running_total | B -> 6 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS19_TC8 | TC-003194 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | B -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS19_TC9 | TC-003195 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase (card issuer declines) → declined | response_check | B -> 6 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR5_TS19_TC10 | TC-003196 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only (card issuer declines) → declined (to confirm) | response_check | B | 1: 1 (FLAG) | pending_sme |
| BR5_TS19_TC11 | TC-003197 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) | response_check | B | 1: 3 (FLAG) | pending_sme |
| BR5_TS19_TC12 | TC-003198 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |
| BR5_TS19_TC13 | TC-003199 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |
| BR5_TS19_TC14 | TC-003200 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 02 (Magnetic Stripe, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |
| BR5_TS19_TC15 | TC-003201 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 91 (Contactless Magnetic Stripe, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |
| BR5_TS19_TC16 | TC-003202 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 79 (Chip Fallback, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |
| BR5_TS19_TC17 | TC-003203 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 82 (Contactless Mobile Commerce Device, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |

### BR5_TS20 BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Credential on File (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS20_TC1 | TC-003204 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only → approved (to confirm) | happy_path | B | 1: 2 (FLAG) | pending_sme |
| BR5_TS20_TC2 | TC-003205 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only with Currency Code Information → approved | happy_path | B | 1: 2 (ASSERT) | pending_sme |
| BR5_TS20_TC3 | TC-003206 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Cancellation → approved | valid_flow | B -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR5_TS20_TC4 | TC-003207 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase → approved | valid_flow | B -> 6 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS20_TC5 | TC-003208 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | B -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR5_TS20_TC6 | TC-003209 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | B -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS20_TC7 | TC-003210 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase, then Totals Request (totals before/after the flow) → approved | running_total | B -> 6 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS20_TC8 | TC-003211 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | B -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS20_TC9 | TC-003212 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase (card issuer declines) → declined | response_check | B -> 6 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR5_TS20_TC10 | TC-003213 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only (card issuer declines) → declined (to confirm) | response_check | B | 1: 1 (FLAG) | pending_sme |
| BR5_TS20_TC11 | TC-003214 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) | response_check | B | 1: 3 (FLAG) | pending_sme |

### BR5_TS21 BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS21_TC1 | TC-003371 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return Local Date and Local Time one byte over its documented maximum length (10) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR5_TS21_TC2 | TC-003215 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR5_TS21_TC3 | TC-003216 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS21_TC4 | TC-003217 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS21_TC5 | TC-003218 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS21_TC6 | TC-003219 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm) | pairwise | 7 | 1: 0 (FLAG) | pending_sme |
| BR5_TS21_TC7 | TC-003220 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR5_TS22 BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS22_TC1 | TC-003365 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Account Number one byte over its documented maximum length (24) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR5_TS22_TC2 | TC-003221 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR5_TS22_TC3 | TC-003222 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS22_TC4 | TC-003223 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS22_TC5 | TC-003224 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS22_TC6 | TC-003225 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm) | pairwise | 7 | 1: 0 (FLAG) | pending_sme |
| BR5_TS22_TC7 | TC-003226 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR5_TS23 BUYPASS ATL105 Discover Network Credit Merchandise Return – Magnetic Stripe (spec_implied)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS23_TC1 | TC-003227 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR5_TS23_TC2 | TC-003228 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS23_TC3 | TC-003229 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS23_TC4 | TC-003230 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS23_TC5 | TC-003231 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR5_TS24 BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS24_TC1 | TC-003232 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR5_TS24_TC2 | TC-003233 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS24_TC3 | TC-003234 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS24_TC4 | TC-003235 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS24_TC5 | TC-003236 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR5_TS25 BUYPASS ATL105 Discover Network Credit Merchandise Return – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS25_TC1 | TC-003366 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Merchandise Return Required field Prompt Code omitted → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR5_TS25_TC2 | TC-003237 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR5_TS25_TC3 | TC-003238 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS25_TC4 | TC-003239 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS25_TC5 | TC-003240 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS25_TC6 | TC-003241 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR5_TS26 BUYPASS ATL105 Discover Network Credit Merchandise Return – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS26_TC1 | TC-003242 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR5_TS26_TC2 | TC-003243 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS26_TC3 | TC-003244 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS26_TC4 | TC-003245 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS26_TC5 | TC-003246 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR5_TS27 BUYPASS ATL105 Discover Network Credit Merchandise Return – Credential on File (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS27_TC1 | TC-003247 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR5_TS27_TC2 | TC-003248 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS27_TC3 | TC-003249 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS27_TC4 | TC-003250 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS27_TC5 | TC-003251 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR5_TS28 BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS28_TC1 | TC-003252 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR5_TS28_TC2 | TC-003253 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR5_TS28_TC3 | TC-003254 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR5_TS28_TC4 | TC-003255 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR5_TS28_TC5 | TC-003256 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR5_TS29 BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS29_TC1 | TC-003257 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR5_TS29_TC2 | TC-003258 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS29_TC3 | TC-003259 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry on a POS terminal with offline pin → approved | pairwise | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR5_TS29_TC4 | TC-003260 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR5_TS30 BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS30_TC1 | TC-003368 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Terminal Identifier one byte over its documented maximum length (22) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR5_TS30_TC2 | TC-003261 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR5_TS30_TC3 | TC-003262 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS30_TC4 | TC-003263 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry on a POS terminal with offline pin → approved | pairwise | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR5_TS30_TC5 | TC-003264 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR5_TS31 BUYPASS ATL105 Discover Network Credit Balance Inquiry – Magnetic Stripe (spec_implied)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS31_TC1 | TC-003265 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR5_TS31_TC2 | TC-003266 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS31_TC3 | TC-003267 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR5_TS32 BUYPASS ATL105 Discover Network Credit Balance Inquiry – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS32_TC1 | TC-003268 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR5_TS32_TC2 | TC-003269 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS32_TC3 | TC-003270 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR5_TS33 BUYPASS ATL105 Discover Network Credit Balance Inquiry – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS33_TC1 | TC-003271 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR5_TS33_TC2 | TC-003272 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS33_TC3 | TC-003273 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR5_TS34 BUYPASS ATL105 Discover Network Credit Balance Inquiry – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS34_TC1 | TC-003274 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR5_TS34_TC2 | TC-003275 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS34_TC3 | TC-003276 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Chip Fallback Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR5_TS35 BUYPASS ATL105 Discover Network Credit Balance Inquiry – Credential on File (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS35_TC1 | TC-003277 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR5_TS35_TC2 | TC-003278 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR5_TS35_TC3 | TC-003279 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Credential on File Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR5_TS36 BUYPASS ATL105 Discover Network Credit Balance Inquiry – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS36_TC1 | TC-003280 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR5_TS36_TC2 | TC-003281 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR5_TS36_TC3 | TC-003282 | BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR5_TS161 BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS161_TC1 | TC-003283 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture → approved (to confirm) | happy_path | 4 | 1: 0 (FLAG) | pending_sme |
| BR5_TS161_TC2 | TC-003285 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture with Purchase Card Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR5_TS161_TC3 | TC-003286 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS161_TC4 | TC-003288 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 4 | 1: 4 (ASSERT) | pending_sme |

### BR5_TS162 BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS162_TC1 | TC-003289 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture → approved (to confirm) | happy_path | 4 | 1: 0 (FLAG) | pending_sme |
| BR5_TS162_TC2 | TC-003291 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture with Purchase Card Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR5_TS162_TC3 | TC-003292 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS162_TC4 | TC-003294 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 4 | 1: 4 (ASSERT) | pending_sme |

### BR5_TS163 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS163_TC1 | TC-003295 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 4 | 1: 0 (FLAG) | pending_sme |
| BR5_TS163_TC2 | TC-003297 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture with Purchase Card Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR5_TS163_TC3 | TC-003298 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS163_TC4 | TC-003300 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 4 | 1: 4 (ASSERT) | pending_sme |

### BR5_TS164 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS164_TC1 | TC-003301 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 4 | 1: 0 (FLAG) | pending_sme |
| BR5_TS164_TC2 | TC-003303 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture with Purchase Card Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR5_TS164_TC3 | TC-003304 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS164_TC4 | TC-003306 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 4 | 1: 4 (ASSERT) | pending_sme |

### BR5_TS165 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS165_TC1 | TC-003307 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 4 | 1: not stated by the spec (FLAG) | pending_sme |
| BR5_TS165_TC2 | TC-003309 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture with Purchase Card Data Segment sent → approved (support to confirm) | decision_table | 4 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR5_TS165_TC3 | TC-003310 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 4 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR5_TS165_TC4 | TC-003312 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (support to confirm) | response_check | 4 | 1: not stated by the spec (FLAG) | pending_sme |

### BR5_TS166 BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS166_TC1 | TC-003313 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only → approved (to confirm) | happy_path | 5 | 1: 2 (FLAG) | pending_sme |
| BR5_TS166_TC2 | TC-003314 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Cancellation → approved | valid_flow | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR5_TS166_TC3 | TC-003315 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS166_TC4 | TC-003316 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 5 -> 4 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR5_TS166_TC5 | TC-003317 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #1] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS166_TC6 | TC-003318 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #1] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS166_TC7 | TC-003319 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 5 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR5_TS166_TC8 | TC-003320 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 5 -> 5 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR5_TS166_TC9 | TC-003321 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #2] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS166_TC10 | TC-003322 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #2] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS166_TC11 | TC-003323 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 5 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |

### BR5_TS167 BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS167_TC1 | TC-003324 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only → approved (to confirm) | happy_path | 5 | 1: 2 (FLAG) | pending_sme |
| BR5_TS167_TC2 | TC-003325 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Cancellation → approved | valid_flow | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR5_TS167_TC3 | TC-003326 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS167_TC4 | TC-003327 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 5 -> 4 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR5_TS167_TC5 | TC-003328 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #1] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS167_TC6 | TC-003329 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #1] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS167_TC7 | TC-003330 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 5 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR5_TS167_TC8 | TC-003331 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 5 -> 5 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR5_TS167_TC9 | TC-003332 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #2] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS167_TC10 | TC-003333 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #2] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS167_TC11 | TC-003334 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 5 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |

### BR5_TS168 BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS168_TC1 | TC-003335 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 5 | 1: 2 (FLAG) | pending_sme |
| BR5_TS168_TC2 | TC-003336 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR5_TS168_TC3 | TC-003337 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS168_TC4 | TC-003338 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 5 -> 4 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR5_TS168_TC5 | TC-003339 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS168_TC6 | TC-003340 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS168_TC7 | TC-003341 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 5 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR5_TS168_TC8 | TC-003342 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 5 -> 5 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR5_TS168_TC9 | TC-003343 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 5 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |

### BR5_TS169 BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS169_TC1 | TC-003344 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 5 | 1: 2 (FLAG) | pending_sme |
| BR5_TS169_TC2 | TC-003345 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR5_TS169_TC3 | TC-003346 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR5_TS169_TC4 | TC-003347 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 5 -> 4 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR5_TS169_TC5 | TC-003348 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS169_TC6 | TC-003349 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR5_TS169_TC7 | TC-003350 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 5 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR5_TS169_TC8 | TC-003351 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 5 -> 5 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR5_TS169_TC9 | TC-003352 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 5 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |

### BR5_TS170 BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS170_TC1 | TC-003353 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm) | happy_path | 5 | 1: not stated by the spec (FLAG) | pending_sme |
| BR5_TS170_TC2 | TC-003354 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 5 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR5_TS170_TC3 | TC-003355 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 5 -> 4 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR5_TS170_TC4 | TC-003356 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 5 -> 4 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR5_TS170_TC5 | TC-003357 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 5 -> 4 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR5_TS170_TC6 | TC-003358 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 5 -> 4 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR5_TS170_TC7 | TC-003359 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm) | valid_flow | 5 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR5_TS170_TC8 | TC-003360 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 5 -> 5 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR5_TS170_TC9 | TC-003361 | BUYPASS ATL105 Discover Network Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 5 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |

### BR5_TS171 BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS171_TC1 | TC-003362 | BUYPASS ATL105 Discover Network Credit SAMPLE MCC 5542 CAT EMV Contact Chip Purchase/Capture on a CAT terminal with offline pin → approved | pairwise | 4 | 1: 0 (ASSERT) | pending_sme |

### BR5_TS172 BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR5_TS172_TC1 | TC-003363 | BUYPASS ATL105 Discover Network Credit SAMPLE MCC 5542 CAT EMV Contactless Chip Purchase/Capture on a CAT terminal with offline pin → approved | pairwise | 4 | 1: 0 (ASSERT) | pending_sme |

## Scenarios without test cases

- BR5_TS37 BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip
- BR5_TS38 BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip
- BR5_TS39 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe
- BR5_TS40 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe
- BR5_TS41 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR5_TS42 BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip
- BR5_TS43 BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip
- BR5_TS44 BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe
- BR5_TS45 BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe
- BR5_TS46 BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device
- BR5_TS47 BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip
- BR5_TS48 BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip
- BR5_TS49 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe
- BR5_TS50 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe
- BR5_TS51 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed
- BR5_TS52 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback
- BR5_TS53 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR5_TS54 BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip
- BR5_TS55 BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip
- BR5_TS56 BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe
- BR5_TS57 BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe
- BR5_TS58 BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed
- BR5_TS59 BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback
- BR5_TS60 BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device
- BR5_TS61 BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip
- BR5_TS62 BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip
- BR5_TS63 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe
- BR5_TS64 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe
- BR5_TS65 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR5_TS66 BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip
- BR5_TS67 BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip
- BR5_TS68 BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe
- BR5_TS69 BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe
- BR5_TS70 BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device
- BR5_TS71 BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip
- BR5_TS72 BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip
- BR5_TS73 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe
- BR5_TS74 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe
- BR5_TS75 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed
- BR5_TS76 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback
- BR5_TS77 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR5_TS78 BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contact Chip
- BR5_TS79 BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contactless Chip
- BR5_TS80 BUYPASS ATL105 Discover Network Credit Merchandise Return – Magnetic Stripe
- BR5_TS81 BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Magnetic Stripe
- BR5_TS82 BUYPASS ATL105 Discover Network Credit Merchandise Return – Manual / Keyed
- BR5_TS83 BUYPASS ATL105 Discover Network Credit Merchandise Return – Chip Fallback
- BR5_TS84 BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Mobile Commerce Device
- BR5_TS85 BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contact Chip
- BR5_TS86 BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contactless Chip
- BR5_TS87 BUYPASS ATL105 Discover Network Credit Balance Inquiry – Magnetic Stripe
- BR5_TS88 BUYPASS ATL105 Discover Network Credit Balance Inquiry – Contactless Magnetic Stripe
- BR5_TS89 BUYPASS ATL105 Discover Network Credit Balance Inquiry – Manual / Keyed
- BR5_TS90 BUYPASS ATL105 Discover Network Credit Balance Inquiry – Chip Fallback
- BR5_TS91 BUYPASS ATL105 Discover Network Credit Balance Inquiry – Contactless Mobile Commerce Device
- BR5_TS92 BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip
- BR5_TS93 BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip
- BR5_TS94 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe
- BR5_TS95 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe
- BR5_TS96 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR5_TS97 BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip
- BR5_TS98 BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip
- BR5_TS99 BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe
- BR5_TS100 BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe
- BR5_TS101 BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device
- BR5_TS102 BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip
- BR5_TS103 BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip
- BR5_TS104 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe
- BR5_TS105 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe
- BR5_TS106 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed
- BR5_TS107 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback
- BR5_TS108 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR5_TS109 BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip
- BR5_TS110 BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip
- BR5_TS111 BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe
- BR5_TS112 BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe
- BR5_TS113 BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed
- BR5_TS114 BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback
- BR5_TS115 BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device
- BR5_TS116 BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contact Chip
- BR5_TS117 BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contactless Chip
- BR5_TS118 BUYPASS ATL105 Discover Network Credit Merchandise Return – Magnetic Stripe
- BR5_TS119 BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Magnetic Stripe
- BR5_TS120 BUYPASS ATL105 Discover Network Credit Merchandise Return – Manual / Keyed
- BR5_TS121 BUYPASS ATL105 Discover Network Credit Merchandise Return – Chip Fallback
- BR5_TS122 BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Mobile Commerce Device
- BR5_TS123 BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contact Chip
- BR5_TS124 BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contactless Chip
- BR5_TS125 BUYPASS ATL105 Discover Network Credit Balance Inquiry – Magnetic Stripe
- BR5_TS126 BUYPASS ATL105 Discover Network Credit Balance Inquiry – Contactless Magnetic Stripe
- BR5_TS127 BUYPASS ATL105 Discover Network Credit Balance Inquiry – Manual / Keyed
- BR5_TS128 BUYPASS ATL105 Discover Network Credit Balance Inquiry – Chip Fallback
- BR5_TS129 BUYPASS ATL105 Discover Network Credit Balance Inquiry – Contactless Mobile Commerce Device
- BR5_TS130 BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip
- BR5_TS131 BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip
- BR5_TS132 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe
- BR5_TS133 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe
- BR5_TS134 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR5_TS135 BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip
- BR5_TS136 BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip
- BR5_TS137 BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe
- BR5_TS138 BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe
- BR5_TS139 BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device
- BR5_TS140 BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip
- BR5_TS141 BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip
- BR5_TS142 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe
- BR5_TS143 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe
- BR5_TS144 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed
- BR5_TS145 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback
- BR5_TS146 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR5_TS147 BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip
- BR5_TS148 BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip
- BR5_TS149 BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe
- BR5_TS150 BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe
- BR5_TS151 BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed
- BR5_TS152 BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback
- BR5_TS153 BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device
- BR5_TS154 BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contact Chip
- BR5_TS155 BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contactless Chip
- BR5_TS156 BUYPASS ATL105 Discover Network Credit Merchandise Return – Magnetic Stripe
- BR5_TS157 BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Magnetic Stripe
- BR5_TS158 BUYPASS ATL105 Discover Network Credit Merchandise Return – Manual / Keyed
- BR5_TS159 BUYPASS ATL105 Discover Network Credit Merchandise Return – Chip Fallback
- BR5_TS160 BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Mobile Commerce Device
- BR5_TS173 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe
- BR5_TS174 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe
- BR5_TS175 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR5_TS176 BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip
- BR5_TS177 BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip
- BR5_TS178 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe
- BR5_TS179 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe
- BR5_TS180 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed
- BR5_TS181 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback
- BR5_TS182 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR5_TS183 BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip
- BR5_TS184 BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip
- BR5_TS185 BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe
- BR5_TS186 BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe
- BR5_TS187 BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed
- BR5_TS188 BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback
- BR5_TS189 BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device
- BR5_TS190 BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contact Chip
- BR5_TS191 BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contactless Chip
- BR5_TS192 BUYPASS ATL105 Discover Network Credit Merchandise Return – Magnetic Stripe
- BR5_TS193 BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Magnetic Stripe
- BR5_TS194 BUYPASS ATL105 Discover Network Credit Merchandise Return – Manual / Keyed
- BR5_TS195 BUYPASS ATL105 Discover Network Credit Merchandise Return – Chip Fallback
- BR5_TS196 BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Mobile Commerce Device
- BR5_TS197 BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contact Chip
- BR5_TS198 BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contactless Chip
- BR5_TS199 BUYPASS ATL105 Discover Network Credit Balance Inquiry – Magnetic Stripe
- BR5_TS200 BUYPASS ATL105 Discover Network Credit Balance Inquiry – Contactless Magnetic Stripe
- BR5_TS201 BUYPASS ATL105 Discover Network Credit Balance Inquiry – Manual / Keyed
- BR5_TS202 BUYPASS ATL105 Discover Network Credit Balance Inquiry – Chip Fallback
- BR5_TS203 BUYPASS ATL105 Discover Network Credit Balance Inquiry – Contactless Mobile Commerce Device
- BR5_TS204 BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip
- BR5_TS205 BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip
- BR5_TS206 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe
- BR5_TS207 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe
- BR5_TS208 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed
- BR5_TS209 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback
- BR5_TS210 BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR5_TS211 BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip
- BR5_TS212 BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip
- BR5_TS213 BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe
- BR5_TS214 BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe
- BR5_TS215 BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed
- BR5_TS216 BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback
- BR5_TS217 BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device
- BR5_TS218 BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contact Chip
- BR5_TS219 BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contactless Chip
- BR5_TS220 BUYPASS ATL105 Discover Network Credit Merchandise Return – Magnetic Stripe
- BR5_TS221 BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Magnetic Stripe
- BR5_TS222 BUYPASS ATL105 Discover Network Credit Merchandise Return – Manual / Keyed
- BR5_TS223 BUYPASS ATL105 Discover Network Credit Merchandise Return – Chip Fallback
- BR5_TS224 BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Mobile Commerce Device
- BR5_TS225 BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contact Chip
- BR5_TS226 BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contactless Chip
- BR5_TS227 BUYPASS ATL105 Discover Network Credit Balance Inquiry – Magnetic Stripe
- BR5_TS228 BUYPASS ATL105 Discover Network Credit Balance Inquiry – Contactless Magnetic Stripe
- BR5_TS229 BUYPASS ATL105 Discover Network Credit Balance Inquiry – Manual / Keyed
- BR5_TS230 BUYPASS ATL105 Discover Network Credit Balance Inquiry – Chip Fallback
- BR5_TS231 BUYPASS ATL105 Discover Network Credit Balance Inquiry – Contactless Mobile Commerce Device

## Planned but not generated

- BR5_TS1 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS1 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 95 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS2 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS2 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 96 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS3 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS3 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 84 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS4 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS4 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 99 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS5 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS5 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 100 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS6 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS6 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 99 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS7 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS7 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 101 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS8 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS8 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 98 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS9 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_PURCHASE
- BR5_TS9 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_PURCHASE
- BR5_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 167 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS10 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_PURCHASE
- BR5_TS10 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_PURCHASE
- BR5_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 164 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 158 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 158 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 161 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 161 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 161 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 161 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 160 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 161 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS19 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_AUTH_ONLY
- BR5_TS19 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_AUTH_ONLY
- BR5_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 160 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS20 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_AUTH_ONLY
- BR5_TS20 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_AUTH_ONLY
- BR5_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 163 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS21 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR5_TS21 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR5_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 171 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS22 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR5_TS22 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR5_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 171 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS23 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR5_TS23 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR5_TS23 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS23 : TEMPLATE_NOT_FOR_SCENARIO: 172 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS24 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR5_TS24 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR5_TS24 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS24 : TEMPLATE_NOT_FOR_SCENARIO: 171 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS25 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR5_TS25 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR5_TS25 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS25 : TEMPLATE_NOT_FOR_SCENARIO: 172 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS26 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR5_TS26 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR5_TS26 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS26 : TEMPLATE_NOT_FOR_SCENARIO: 172 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS27 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR5_TS27 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR5_TS27 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS27 : TEMPLATE_NOT_FOR_SCENARIO: 172 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS28 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR5_TS28 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR5_TS28 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS28 : TEMPLATE_NOT_FOR_SCENARIO: 172 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS29 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR5_TS29 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR5_TS29 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS29 : TEMPLATE_NOT_FOR_SCENARIO: 174 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS30 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR5_TS30 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR5_TS30 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS30 : TEMPLATE_NOT_FOR_SCENARIO: 174 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS31 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR5_TS31 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR5_TS31 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS31 : TEMPLATE_NOT_FOR_SCENARIO: 175 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS32 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR5_TS32 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR5_TS32 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS32 : TEMPLATE_NOT_FOR_SCENARIO: 175 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS33 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR5_TS33 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR5_TS33 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS33 : TEMPLATE_NOT_FOR_SCENARIO: 175 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS34 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR5_TS34 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR5_TS34 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS34 : TEMPLATE_NOT_FOR_SCENARIO: 175 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS35 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR5_TS35 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR5_TS35 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS35 : TEMPLATE_NOT_FOR_SCENARIO: 175 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS36 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR5_TS36 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR5_TS36 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS36 : TEMPLATE_NOT_FOR_SCENARIO: 175 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS47 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS47 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS47 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS47 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS48 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS48 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS48 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS48 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS49 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS49 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS49 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS49 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS50 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS50 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS50 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS50 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS51 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS51 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS51 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS51 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS52 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS52 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS52 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS52 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS53 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS53 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS53 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS53 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS54 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS54 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS54 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS54 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS55 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS55 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS55 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS55 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS56 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS56 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS56 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS56 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS57 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS57 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS57 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS57 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS58 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS58 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS58 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS58 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS59 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS59 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS59 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS59 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS60 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS60 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR5_TS60 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS60 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS71 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS71 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS71 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS71 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS72 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS72 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS72 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS72 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS73 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS73 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS73 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS73 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS74 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS74 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS74 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS74 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS75 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS75 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS75 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS75 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS76 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS76 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS76 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS76 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS77 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS77 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS77 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS77 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS78 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS78 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS78 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS78 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS79 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS79 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS79 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS79 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS80 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS80 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS80 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS80 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS81 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS81 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS81 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS81 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS82 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS82 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS82 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS82 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS83 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS83 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS83 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS83 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS84 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS84 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS84 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS84 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS85 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS85 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS85 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS85 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS86 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS86 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS86 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS86 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS87 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS87 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS87 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS87 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS88 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS88 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS88 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS88 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS89 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS89 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS89 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS89 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS90 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS90 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS90 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS90 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS91 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS91 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR5_TS91 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS91 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS140 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS140 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS140 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS140 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS141 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS141 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS141 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS141 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS142 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS142 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS142 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS142 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS143 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS143 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS143 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS143 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS144 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS144 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS144 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS144 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS145 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS145 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS145 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS145 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS146 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS146 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS146 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS146 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS147 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS147 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS147 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS147 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS148 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS148 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS148 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS148 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS149 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS149 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS149 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS149 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS150 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS150 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS150 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS150 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS151 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS151 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS151 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS151 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS152 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS152 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS152 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS152 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS153 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS153 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS153 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS153 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS154 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS154 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS154 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS154 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS155 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS155 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS155 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS155 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS156 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS156 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS156 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS156 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS157 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS157 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS157 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS157 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS158 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS158 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS158 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS158 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS159 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS159 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS159 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS159 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS160 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS160 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR5_TS160 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS160 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS161 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS161 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS161 G-VF-bde6da21d3: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR5_TS161 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS161 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS162 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS162 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS162 G-VF-bde6da21d3: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR5_TS162 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS162 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS163 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS163 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS163 G-VF-bde6da21d3: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR5_TS163 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS163 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS164 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS164 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS164 G-VF-bde6da21d3: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR5_TS164 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS164 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS165 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS165 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS165 G-VF-bde6da21d3: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR5_TS165 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS165 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS166 G-VF-08cf228c6b: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR5_TS166 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS166 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS167 G-VF-08cf228c6b: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR5_TS167 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS167 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS168 G-VF-08cf228c6b: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR5_TS168 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS168 : TEMPLATE_NOT_FOR_SCENARIO: 26 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS169 G-VF-08cf228c6b: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR5_TS169 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS169 : TEMPLATE_NOT_FOR_SCENARIO: 26 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS170 G-VF-08cf228c6b: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR5_TS170 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS170 : TEMPLATE_NOT_FOR_SCENARIO: 26 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS171 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS171 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS171 G-VF-bde6da21d3: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR5_TS171 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS171 : TEMPLATE_NOT_FOR_SCENARIO: 29 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS172 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS172 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS172 G-VF-bde6da21d3: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR5_TS172 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS172 : TEMPLATE_NOT_FOR_SCENARIO: 29 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS173 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS173 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS173 G-VF-bde6da21d3: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR5_TS173 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS173 : TEMPLATE_NOT_FOR_SCENARIO: 30 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS174 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS174 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS174 G-VF-bde6da21d3: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR5_TS174 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS174 : TEMPLATE_NOT_FOR_SCENARIO: 30 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS175 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS175 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR5_TS175 G-VF-bde6da21d3: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR5_TS175 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR5_TS175 : TEMPLATE_NOT_FOR_SCENARIO: 30 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR5_TS37 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS38 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS39 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS40 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS41 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS42 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS43 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS44 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS45 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS46 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS61 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS62 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS63 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS64 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS65 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS66 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS67 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS68 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS69 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS70 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS92 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS93 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS94 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS95 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS96 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS97 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS98 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS99 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS100 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS101 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS102 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS103 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS104 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS105 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS106 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS107 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS108 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS109 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS110 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS111 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS112 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS113 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS114 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS115 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS116 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS117 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS118 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS119 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS120 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS121 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS122 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS123 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS124 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS125 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS126 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS127 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS128 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS129 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS130 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS131 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS132 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS133 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS134 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS135 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS136 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS137 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS138 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS139 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS176 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS177 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS178 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS179 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS180 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS181 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS182 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS183 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS184 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS185 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS186 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS187 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS188 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS189 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS190 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS191 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS192 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS193 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS194 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS195 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS196 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS197 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS198 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS199 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS200 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS201 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS202 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS203 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS204 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS205 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS206 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS207 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS208 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS209 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS210 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS211 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS212 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS213 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS214 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS215 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS216 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS217 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS218 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS219 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS220 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS221 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS222 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS223 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS224 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS225 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS226 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS227 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS228 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS229 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS230 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR5_TS231 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

34 of 34 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (59)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@MCC_5542 | S-MCC_5542-01: a leg category is not CAT-allowed (p.83) |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | S-MCC_5542-01: a leg category is not CAT-allowed (p.83) |
| scenario_without_test_cases | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | S-MCC_5542-01: a leg category is not CAT-allowed (p.83) |

## Validation findings

- T3_entry_lifecycle: TC-002804 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-002805 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-002806 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-002807 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-002809 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-002810 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-002810 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-002810 step 4: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-002811 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-002812 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-003012 step 1: required Segment 123 not populated
- T3_entry_lifecycle: TC-003093 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-003094 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-003095 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-003095 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-003096 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-003096 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-003097 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-003098 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-003099 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-003101 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-003101 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-003102 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-003103 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-003105 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-003228 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-003229 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-003285 step 1: required Segment 104 not populated
- T4_required_segment: TC-003291 step 1: required Segment 104 not populated
- T4_required_segment: TC-003297 step 1: required Segment 104 not populated
- T3_entry_lifecycle: TC-003298 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-003303 step 1: required Segment 104 not populated
- T4_required_segment: TC-003309 step 1: required Segment 104 not populated
- T3_entry_lifecycle: TC-003336 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-003337 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-003338 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-003338 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-003339 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-003340 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-003341 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-003343 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-003343 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- no_baseline: scenario TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@MCC_5542 (BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip) has test cases but no positive baseline
- no_baseline: scenario TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@MCC_5542 (BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip) has test cases but no positive baseline
