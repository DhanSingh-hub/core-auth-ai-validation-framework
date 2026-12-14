# Test cases - BR38 BUYPASS ATL105 A Toda Hora Banco Popular EBT

Build `full-atl105-88470c566c`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 84 |
| Test cases | 148 |
| By status | pending_sme: 148 |
| By polarity | Positive: 137, Negative: 11 |
| Verification | PASS: 148 |
| Verification level | PASS: 135, PASS_WITH_ADVISORIES: 13 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 122, ASSERT: 18, INFER: 8 |
| Scenarios with test cases | 12 / 84 |
| Validation | 15 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 49 |
| decision_table Decision table | 21 |
| valid_flow Valid flow | 24 |
| fault_recovery Fault / recovery | 8 |
| idempotency_retry Idempotency / duplicate / retry | 4 |
| running_total Running total / state | 24 |
| response_check Response / oracle check | 17 |
| single_rule_broken Single rule broken | 1 |

## BR38 BUYPASS ATL105 A Toda Hora Banco Popular EBT


### BR38_TS1 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR38_TS1_TC1 | TC-012621 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR38_TS1_TC2 | TC-012622 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR38_TS1_TC3 | TC-012624 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR38_TS1_TC4 | TC-012625 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR38_TS1_TC5 | TC-012626 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR38_TS1_TC6 | TC-012628 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR38_TS1_TC7 | TC-012629 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR38_TS1_TC8 | TC-012633 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR38_TS1_TC9 | TC-012634 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR38_TS1_TC10 | TC-012635 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR38_TS1_TC11 | TC-012636 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR38_TS1_TC12 | TC-012637 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR38_TS1_TC13 | TC-012639 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR38_TS1_TC14 | TC-012640 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | pending_sme |
| BR38_TS1_TC15 | TC-012641 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR38_TS1_TC16 | TC-012642 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR38_TS1_TC17 | TC-012643 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR38_TS1_TC18 | TC-012644 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR38_TS1_TC19 | TC-012645 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR38_TS1_TC20 | TC-012646 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR38_TS1_TC21 | TC-012647 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR38_TS1_TC22 | TC-012648 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR38_TS1_TC23 | TC-012649 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR38_TS1_TC24 | TC-012650 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR38_TS1_TC25 | TC-012651 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR38_TS1_TC26 | TC-012654 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR38_TS1_TC27 | TC-012656 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR38_TS1_TC28 | TC-012657 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS1_TC29 | TC-012658 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS1_TC30 | TC-012659 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS1_TC31 | TC-012660 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME | happy_path | S | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS1_TC32 | TC-012661 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR38_TS2 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR38_TS2_TC1 | TC-012662 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS2_TC2 | TC-012663 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS2_TC3 | TC-012665 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS2_TC4 | TC-012666 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS2_TC5 | TC-012667 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS2_TC6 | TC-012669 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS2_TC7 | TC-012670 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS2_TC8 | TC-012674 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS2_TC9 | TC-012675 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS2_TC10 | TC-012676 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS2_TC11 | TC-012677 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS2_TC12 | TC-012679 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS2_TC13 | TC-012680 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS2_TC14 | TC-012681 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS2_TC15 | TC-012682 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS2_TC16 | TC-012683 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS2_TC17 | TC-012684 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR38_TS2_TC18 | TC-012685 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS2_TC19 | TC-012686 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR38_TS2_TC20 | TC-012687 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR38_TS2_TC21 | TC-012688 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR38_TS2_TC22 | TC-012689 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS2_TC23 | TC-012691 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS2_TC24 | TC-012692 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS2_TC25 | TC-012694 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR38_TS3 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR38_TS3_TC1 | TC-012695 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS3_TC2 | TC-012696 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS3_TC3 | TC-012698 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS3_TC4 | TC-012699 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS3_TC5 | TC-012700 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS3_TC6 | TC-012702 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS3_TC7 | TC-012703 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS3_TC8 | TC-012707 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS3_TC9 | TC-012708 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS3_TC10 | TC-012709 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS3_TC11 | TC-012710 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS3_TC12 | TC-012712 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS3_TC13 | TC-012713 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS3_TC14 | TC-012714 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS3_TC15 | TC-012715 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS3_TC16 | TC-012716 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS3_TC17 | TC-012717 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS3_TC18 | TC-012718 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR38_TS3_TC19 | TC-012719 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS3_TC20 | TC-012720 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR38_TS3_TC21 | TC-012721 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR38_TS3_TC22 | TC-012722 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR38_TS3_TC23 | TC-012723 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS3_TC24 | TC-012725 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS3_TC25 | TC-012726 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS3_TC26 | TC-012728 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR38_TS4 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR38_TS4_TC1 | TC-012729 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS4_TC2 | TC-012730 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS4_TC3 | TC-012732 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS4_TC4 | TC-012733 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS4_TC5 | TC-012734 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS4_TC6 | TC-012736 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS4_TC7 | TC-012737 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS4_TC8 | TC-012741 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS4_TC9 | TC-012742 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS4_TC10 | TC-012743 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS4_TC11 | TC-012744 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS4_TC12 | TC-012746 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS4_TC13 | TC-012747 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS4_TC14 | TC-012748 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS4_TC15 | TC-012749 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS4_TC16 | TC-012750 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS4_TC17 | TC-012751 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS4_TC18 | TC-012752 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR38_TS4_TC19 | TC-012753 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS4_TC20 | TC-012754 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR38_TS4_TC21 | TC-012755 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR38_TS4_TC22 | TC-012756 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR38_TS4_TC23 | TC-012757 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS4_TC24 | TC-012759 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS4_TC25 | TC-012760 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS4_TC26 | TC-012762 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR38_TS5 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR38_TS5_TC1 | TC-012763 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR38_TS5_TC2 | TC-012764 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR38_TS5_TC3 | TC-012765 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR38_TS5_TC4 | TC-012766 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR38_TS5_TC5 | TC-012767 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR38_TS6 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR38_TS6_TC1 | TC-012769 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS6_TC2 | TC-012770 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS6_TC3 | TC-012771 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS6_TC4 | TC-012772 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR38_TS6_TC5 | TC-012773 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS6_TC6 | TC-012774 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR38_TS7 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR38_TS7_TC1 | TC-012775 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS7_TC2 | TC-012776 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS7_TC3 | TC-012777 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS7_TC4 | TC-012778 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR38_TS7_TC5 | TC-012779 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS7_TC6 | TC-012780 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR38_TS8 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR38_TS8_TC1 | TC-012803 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Nonfuel Amount one byte over its documented maximum length (7) → declined (support to confirm) | single_rule_broken | Financial Transaction Request | not stated by the spec (FLAG) | pending_sme |
| BR38_TS8_TC2 | TC-012781 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS8_TC3 | TC-012782 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS8_TC4 | TC-012783 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS8_TC5 | TC-012784 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR38_TS8_TC6 | TC-012785 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS8_TC7 | TC-012786 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR38_TS9 BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR38_TS9_TC1 | TC-012787 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR38_TS9_TC2 | TC-012788 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074] | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR38_TS9_TC3 | TC-012789 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR38_TS10 BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR38_TS10_TC1 | TC-012791 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS10_TC2 | TC-012792 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS10_TC3 | TC-012793 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS10_TC4 | TC-012794 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR38_TS11 BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR38_TS11_TC1 | TC-012795 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS11_TC2 | TC-012796 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS11_TC3 | TC-012797 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS11_TC4 | TC-012798 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR38_TS12 BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR38_TS12_TC1 | TC-012799 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS12_TC2 | TC-012800 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR38_TS12_TC3 | TC-012801 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR38_TS12_TC4 | TC-012802 | BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

## Scenarios without test cases

- BR38_TS13 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe
- BR38_TS14 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe
- BR38_TS15 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed
- BR38_TS16 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR38_TS17 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe
- BR38_TS18 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe
- BR38_TS19 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed
- BR38_TS20 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR38_TS21 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Magnetic Stripe
- BR38_TS22 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Magnetic Stripe
- BR38_TS23 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Manual / Keyed
- BR38_TS24 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Mobile Commerce Device
- BR38_TS25 BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Magnetic Stripe
- BR38_TS26 BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Magnetic Stripe
- BR38_TS27 BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Manual / Keyed
- BR38_TS28 BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Mobile Commerce Device
- BR38_TS29 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe
- BR38_TS30 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe
- BR38_TS31 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed
- BR38_TS32 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR38_TS33 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Magnetic Stripe
- BR38_TS34 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Magnetic Stripe
- BR38_TS35 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Manual / Keyed
- BR38_TS36 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Mobile Commerce Device
- BR38_TS37 BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Magnetic Stripe
- BR38_TS38 BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Magnetic Stripe
- BR38_TS39 BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Manual / Keyed
- BR38_TS40 BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Mobile Commerce Device
- BR38_TS41 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe
- BR38_TS42 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe
- BR38_TS43 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed
- BR38_TS44 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR38_TS45 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Magnetic Stripe
- BR38_TS46 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Magnetic Stripe
- BR38_TS47 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Manual / Keyed
- BR38_TS48 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Mobile Commerce Device
- BR38_TS49 BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Magnetic Stripe
- BR38_TS50 BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Magnetic Stripe
- BR38_TS51 BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Manual / Keyed
- BR38_TS52 BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Mobile Commerce Device
- BR38_TS53 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe
- BR38_TS54 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe
- BR38_TS55 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed
- BR38_TS56 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR38_TS57 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Magnetic Stripe
- BR38_TS58 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Magnetic Stripe
- BR38_TS59 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Manual / Keyed
- BR38_TS60 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Mobile Commerce Device
- BR38_TS61 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe
- BR38_TS62 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe
- BR38_TS63 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed
- BR38_TS64 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR38_TS65 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Magnetic Stripe
- BR38_TS66 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Magnetic Stripe
- BR38_TS67 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Manual / Keyed
- BR38_TS68 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Mobile Commerce Device
- BR38_TS69 BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Magnetic Stripe
- BR38_TS70 BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Magnetic Stripe
- BR38_TS71 BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Manual / Keyed
- BR38_TS72 BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Mobile Commerce Device
- BR38_TS73 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Magnetic Stripe
- BR38_TS74 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Magnetic Stripe
- BR38_TS75 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Manual / Keyed
- BR38_TS76 BUYPASS ATL105 A Toda Hora Banco Popular EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR38_TS77 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Magnetic Stripe
- BR38_TS78 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Magnetic Stripe
- BR38_TS79 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Manual / Keyed
- BR38_TS80 BUYPASS ATL105 A Toda Hora Banco Popular EBT Merchandise Return – Contactless Mobile Commerce Device
- BR38_TS81 BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Magnetic Stripe
- BR38_TS82 BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Magnetic Stripe
- BR38_TS83 BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Manual / Keyed
- BR38_TS84 BUYPASS ATL105 A Toda Hora Banco Popular EBT Balance Inquiry – Contactless Mobile Commerce Device

## Planned but not generated

- BR38_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 22 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 31 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 31 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 32 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 93 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 93 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 93 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 93 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 96 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 96 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 96 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 96 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS23 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS23 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS24 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS24 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS25 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS25 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS26 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS26 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS27 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS27 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS28 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS28 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS53 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS53 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS54 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS54 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS55 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS55 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS56 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS56 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS57 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS57 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS58 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS58 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS59 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS59 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS60 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR38_TS60 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR38_TS29 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS30 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS31 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS32 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS33 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS34 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS35 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS36 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS37 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS38 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS39 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS40 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS41 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS42 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS43 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS44 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS45 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS46 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS47 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS48 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS49 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS50 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS51 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS52 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS61 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS62 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS63 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS64 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS65 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS66 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS67 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS68 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS69 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS70 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS71 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS72 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS73 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS74 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS75 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS76 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS77 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS78 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS79 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS80 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS81 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS82 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS83 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR38_TS84 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

12 of 12 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (24)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |

## Validation findings

- T3_entry_lifecycle: TC-012641 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-012642 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-012643 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-012644 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-012646 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-012646 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-012647 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-012648 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-012648 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-012648 step 4: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-012649 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-012650 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-012746 step 1: required Segment 123 not populated
- T3_entry_lifecycle: TC-012765 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-012766 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
