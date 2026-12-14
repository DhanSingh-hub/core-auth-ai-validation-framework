# Test cases - BR70 BUYPASS ATL105 A Toda Hora Global EBT

Build `full-atl105-42e84be46d`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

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

## BR70 BUYPASS ATL105 A Toda Hora Global EBT


### BR70_TS1 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR70_TS1_TC1 | TC-019595 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR70_TS1_TC2 | TC-019596 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR70_TS1_TC3 | TC-019598 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR70_TS1_TC4 | TC-019599 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR70_TS1_TC5 | TC-019600 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR70_TS1_TC6 | TC-019602 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR70_TS1_TC7 | TC-019603 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR70_TS1_TC8 | TC-019607 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR70_TS1_TC9 | TC-019608 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR70_TS1_TC10 | TC-019609 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR70_TS1_TC11 | TC-019610 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR70_TS1_TC12 | TC-019611 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR70_TS1_TC13 | TC-019613 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR70_TS1_TC14 | TC-019614 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | pending_sme |
| BR70_TS1_TC15 | TC-019615 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR70_TS1_TC16 | TC-019616 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR70_TS1_TC17 | TC-019617 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR70_TS1_TC18 | TC-019618 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR70_TS1_TC19 | TC-019619 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR70_TS1_TC20 | TC-019620 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR70_TS1_TC21 | TC-019621 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR70_TS1_TC22 | TC-019622 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR70_TS1_TC23 | TC-019623 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR70_TS1_TC24 | TC-019624 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR70_TS1_TC25 | TC-019625 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR70_TS1_TC26 | TC-019628 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR70_TS1_TC27 | TC-019630 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR70_TS1_TC28 | TC-019631 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS1_TC29 | TC-019632 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS1_TC30 | TC-019633 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS1_TC31 | TC-019634 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME | happy_path | S | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS1_TC32 | TC-019635 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR70_TS2 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR70_TS2_TC1 | TC-019636 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS2_TC2 | TC-019637 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS2_TC3 | TC-019639 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS2_TC4 | TC-019640 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS2_TC5 | TC-019641 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS2_TC6 | TC-019643 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS2_TC7 | TC-019644 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS2_TC8 | TC-019648 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS2_TC9 | TC-019649 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS2_TC10 | TC-019650 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS2_TC11 | TC-019651 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS2_TC12 | TC-019653 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS2_TC13 | TC-019654 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS2_TC14 | TC-019655 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS2_TC15 | TC-019656 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS2_TC16 | TC-019657 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS2_TC17 | TC-019658 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR70_TS2_TC18 | TC-019659 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS2_TC19 | TC-019660 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR70_TS2_TC20 | TC-019661 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR70_TS2_TC21 | TC-019662 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR70_TS2_TC22 | TC-019663 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS2_TC23 | TC-019665 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS2_TC24 | TC-019666 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS2_TC25 | TC-019668 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR70_TS3 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR70_TS3_TC1 | TC-019669 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS3_TC2 | TC-019670 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS3_TC3 | TC-019672 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS3_TC4 | TC-019673 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS3_TC5 | TC-019674 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS3_TC6 | TC-019676 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS3_TC7 | TC-019677 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS3_TC8 | TC-019681 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS3_TC9 | TC-019682 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS3_TC10 | TC-019683 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS3_TC11 | TC-019684 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS3_TC12 | TC-019686 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS3_TC13 | TC-019687 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS3_TC14 | TC-019688 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS3_TC15 | TC-019689 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS3_TC16 | TC-019690 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS3_TC17 | TC-019691 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS3_TC18 | TC-019692 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR70_TS3_TC19 | TC-019693 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS3_TC20 | TC-019694 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR70_TS3_TC21 | TC-019695 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR70_TS3_TC22 | TC-019696 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR70_TS3_TC23 | TC-019697 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS3_TC24 | TC-019699 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS3_TC25 | TC-019700 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS3_TC26 | TC-019702 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR70_TS4 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR70_TS4_TC1 | TC-019703 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS4_TC2 | TC-019704 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS4_TC3 | TC-019706 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS4_TC4 | TC-019707 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS4_TC5 | TC-019708 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS4_TC6 | TC-019710 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS4_TC7 | TC-019711 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS4_TC8 | TC-019715 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS4_TC9 | TC-019716 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS4_TC10 | TC-019717 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS4_TC11 | TC-019718 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS4_TC12 | TC-019720 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS4_TC13 | TC-019721 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS4_TC14 | TC-019722 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS4_TC15 | TC-019723 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS4_TC16 | TC-019724 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS4_TC17 | TC-019725 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS4_TC18 | TC-019726 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR70_TS4_TC19 | TC-019727 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS4_TC20 | TC-019728 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR70_TS4_TC21 | TC-019729 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR70_TS4_TC22 | TC-019730 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR70_TS4_TC23 | TC-019731 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS4_TC24 | TC-019733 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS4_TC25 | TC-019734 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS4_TC26 | TC-019736 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR70_TS5 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR70_TS5_TC1 | TC-019737 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR70_TS5_TC2 | TC-019738 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR70_TS5_TC3 | TC-019739 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR70_TS5_TC4 | TC-019740 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR70_TS5_TC5 | TC-019741 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR70_TS6 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR70_TS6_TC1 | TC-019743 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS6_TC2 | TC-019744 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS6_TC3 | TC-019745 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS6_TC4 | TC-019746 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR70_TS6_TC5 | TC-019747 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS6_TC6 | TC-019748 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR70_TS7 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR70_TS7_TC1 | TC-019749 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS7_TC2 | TC-019750 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS7_TC3 | TC-019751 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS7_TC4 | TC-019752 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR70_TS7_TC5 | TC-019753 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS7_TC6 | TC-019754 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR70_TS8 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR70_TS8_TC1 | TC-019777 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Nonfuel Amount one byte over its documented maximum length (7) → declined (support to confirm) | single_rule_broken | Financial Transaction Request | not stated by the spec (FLAG) | pending_sme |
| BR70_TS8_TC2 | TC-019755 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS8_TC3 | TC-019756 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS8_TC4 | TC-019757 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS8_TC5 | TC-019758 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR70_TS8_TC6 | TC-019759 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS8_TC7 | TC-019760 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR70_TS9 BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR70_TS9_TC1 | TC-019761 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR70_TS9_TC2 | TC-019762 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074] | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR70_TS9_TC3 | TC-019763 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR70_TS10 BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR70_TS10_TC1 | TC-019765 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS10_TC2 | TC-019766 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS10_TC3 | TC-019767 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS10_TC4 | TC-019768 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR70_TS11 BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR70_TS11_TC1 | TC-019769 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS11_TC2 | TC-019770 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS11_TC3 | TC-019771 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS11_TC4 | TC-019772 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR70_TS12 BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR70_TS12_TC1 | TC-019773 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS12_TC2 | TC-019774 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR70_TS12_TC3 | TC-019775 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR70_TS12_TC4 | TC-019776 | BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

## Scenarios without test cases

- BR70_TS13 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe
- BR70_TS14 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe
- BR70_TS15 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed
- BR70_TS16 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR70_TS17 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe
- BR70_TS18 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe
- BR70_TS19 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed
- BR70_TS20 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR70_TS21 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Magnetic Stripe
- BR70_TS22 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Magnetic Stripe
- BR70_TS23 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Manual / Keyed
- BR70_TS24 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Mobile Commerce Device
- BR70_TS25 BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Magnetic Stripe
- BR70_TS26 BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Magnetic Stripe
- BR70_TS27 BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Manual / Keyed
- BR70_TS28 BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Mobile Commerce Device
- BR70_TS29 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe
- BR70_TS30 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe
- BR70_TS31 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed
- BR70_TS32 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR70_TS33 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Magnetic Stripe
- BR70_TS34 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Magnetic Stripe
- BR70_TS35 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Manual / Keyed
- BR70_TS36 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Mobile Commerce Device
- BR70_TS37 BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Magnetic Stripe
- BR70_TS38 BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Magnetic Stripe
- BR70_TS39 BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Manual / Keyed
- BR70_TS40 BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Mobile Commerce Device
- BR70_TS41 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe
- BR70_TS42 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe
- BR70_TS43 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed
- BR70_TS44 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR70_TS45 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Magnetic Stripe
- BR70_TS46 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Magnetic Stripe
- BR70_TS47 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Manual / Keyed
- BR70_TS48 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Mobile Commerce Device
- BR70_TS49 BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Magnetic Stripe
- BR70_TS50 BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Magnetic Stripe
- BR70_TS51 BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Manual / Keyed
- BR70_TS52 BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Mobile Commerce Device
- BR70_TS53 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe
- BR70_TS54 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe
- BR70_TS55 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed
- BR70_TS56 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR70_TS57 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Magnetic Stripe
- BR70_TS58 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Magnetic Stripe
- BR70_TS59 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Manual / Keyed
- BR70_TS60 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Mobile Commerce Device
- BR70_TS61 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe
- BR70_TS62 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe
- BR70_TS63 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed
- BR70_TS64 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR70_TS65 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Magnetic Stripe
- BR70_TS66 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Magnetic Stripe
- BR70_TS67 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Manual / Keyed
- BR70_TS68 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Mobile Commerce Device
- BR70_TS69 BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Magnetic Stripe
- BR70_TS70 BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Magnetic Stripe
- BR70_TS71 BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Manual / Keyed
- BR70_TS72 BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Mobile Commerce Device
- BR70_TS73 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Magnetic Stripe
- BR70_TS74 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Magnetic Stripe
- BR70_TS75 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Manual / Keyed
- BR70_TS76 BUYPASS ATL105 A Toda Hora Global EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR70_TS77 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Magnetic Stripe
- BR70_TS78 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Magnetic Stripe
- BR70_TS79 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Manual / Keyed
- BR70_TS80 BUYPASS ATL105 A Toda Hora Global EBT Merchandise Return – Contactless Mobile Commerce Device
- BR70_TS81 BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Magnetic Stripe
- BR70_TS82 BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Magnetic Stripe
- BR70_TS83 BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Manual / Keyed
- BR70_TS84 BUYPASS ATL105 A Toda Hora Global EBT Balance Inquiry – Contactless Mobile Commerce Device

## Planned but not generated

- BR70_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 22 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 31 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 31 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 32 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 93 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 93 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 93 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 93 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 96 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 96 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 96 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 96 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS23 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS23 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS24 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS24 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS25 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS25 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS26 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS26 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS27 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS27 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS28 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS28 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS53 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS53 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS54 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS54 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS55 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS55 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS56 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS56 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS57 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS57 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS58 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS58 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS59 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS59 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS60 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR70_TS60 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR70_TS29 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS30 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS31 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS32 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS33 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS34 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS35 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS36 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS37 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS38 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS39 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS40 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS41 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS42 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS43 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS44 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS45 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS46 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS47 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS48 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS49 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS50 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS51 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS52 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS61 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS62 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS63 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS64 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS65 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS66 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS67 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS68 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS69 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS70 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS71 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS72 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS73 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS74 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS75 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS76 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS77 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS78 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS79 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS80 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS81 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS82 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS83 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR70_TS84 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

12 of 12 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (24)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-A_TODA_HORA_GLOBAL-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |

## Validation findings

- T3_entry_lifecycle: TC-019615 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-019616 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-019617 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-019618 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-019620 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-019620 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-019621 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-019622 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-019622 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-019622 step 4: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-019623 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-019624 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-019720 step 1: required Segment 123 not populated
- T3_entry_lifecycle: TC-019739 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-019740 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
