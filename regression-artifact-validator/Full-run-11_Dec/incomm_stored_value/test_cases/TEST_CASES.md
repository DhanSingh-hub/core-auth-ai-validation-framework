# Test cases - BR17 BUYPASS ATL105 InComm Stored Value

Build `full-atl105-2410bba655`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 232 |
| Test cases | 237 |
| By status | pending_sme: 237 |
| By polarity | Positive: 194, Negative: 43 |
| Verification | PASS: 237 |
| Verification level | PASS: 232, PASS_WITH_ADVISORIES: 5 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 199, ASSERT: 18, INFER: 20 |
| Scenarios with test cases | 40 / 232 |
| Validation | 25 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 66 |
| valid_flow Valid flow | 36 |
| fault_recovery Fault / recovery | 8 |
| idempotency_retry Idempotency / duplicate / retry | 4 |
| running_total Running total / state | 56 |
| response_check Response / oracle check | 43 |
| decision_table Decision table | 17 |
| invalid_transition Invalid state transition | 4 |
| single_rule_broken Single rule broken | 3 |

## BR17 BUYPASS ATL105 InComm Stored Value


### BR17_TS1 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS1_TC1 | TC-006554 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR17_TS1_TC2 | TC-006555 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR17_TS1_TC3 | TC-006556 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR17_TS1_TC4 | TC-006557 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR17_TS1_TC5 | TC-006558 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR17_TS1_TC6 | TC-006559 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR17_TS1_TC7 | TC-006560 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR17_TS1_TC8 | TC-006561 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR17_TS1_TC9 | TC-006562 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR17_TS1_TC10 | TC-006563 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR17_TS2 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS2_TC1 | TC-006565 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS2_TC2 | TC-006566 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS2_TC3 | TC-006567 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS2_TC4 | TC-006568 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS2_TC5 | TC-006569 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR17_TS2_TC6 | TC-006570 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS2_TC7 | TC-006571 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR17_TS2_TC8 | TC-006572 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR17_TS2_TC9 | TC-006573 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR17_TS2_TC10 | TC-006574 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS2_TC11 | TC-006576 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS3 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS3_TC1 | TC-006577 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS3_TC2 | TC-006578 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS3_TC3 | TC-006579 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS3_TC4 | TC-006580 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS3_TC5 | TC-006581 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR17_TS3_TC6 | TC-006582 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS3_TC7 | TC-006583 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR17_TS3_TC8 | TC-006584 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR17_TS3_TC9 | TC-006585 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR17_TS3_TC10 | TC-006586 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS3_TC11 | TC-006587 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS4 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS4_TC1 | TC-006588 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS4_TC2 | TC-006589 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS4_TC3 | TC-006590 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS4_TC4 | TC-006591 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS4_TC5 | TC-006592 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR17_TS4_TC6 | TC-006593 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS4_TC7 | TC-006594 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR17_TS4_TC8 | TC-006595 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR17_TS4_TC9 | TC-006596 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR17_TS4_TC10 | TC-006597 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS4_TC11 | TC-006598 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS5 BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS5_TC1 | TC-006599 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR17_TS5_TC2 | TC-006601 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR17_TS5_TC3 | TC-006602 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR17_TS5_TC4 | TC-006603 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR17_TS5_TC5 | TC-006605 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR17_TS5_TC6 | TC-006606 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR17_TS5_TC7 | TC-006610 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 3 | 1: 2 (FLAG) | pending_sme |
| BR17_TS5_TC8 | TC-006611 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm) | decision_table | 3 | 1: 3 (FLAG) | pending_sme |
| BR17_TS5_TC9 | TC-006612 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved | decision_table | 3 | 1: 2 (ASSERT) | pending_sme |
| BR17_TS5_TC10 | TC-006613 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved | decision_table | 3 | 1: 2 (ASSERT) | pending_sme |
| BR17_TS5_TC11 | TC-006614 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 with the table sent) → approved | decision_table | 3 | 1: 2 (ASSERT) | pending_sme |
| BR17_TS5_TC12 | TC-006615 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 without the table) → declined (to confirm) | decision_table | 3 | 1: 1 (FLAG) | pending_sme |
| BR17_TS5_TC13 | TC-006616 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR17_TS5_TC14 | TC-006617 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR17_TS5_TC15 | TC-006618 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR17_TS5_TC16 | TC-006619 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR17_TS5_TC17 | TC-006620 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR17_TS5_TC18 | TC-006621 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR17_TS5_TC19 | TC-006622 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) | valid_flow | 3 -> 3 | 1: F (FLAG) ; 2: 2 (FLAG) | pending_sme |
| BR17_TS5_TC20 | TC-006623 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR17_TS5_TC21 | TC-006624 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR17_TS5_TC22 | TC-006625 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR17_TS5_TC23 | TC-006626 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR17_TS5_TC24 | TC-006628 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR17_TS5_TC25 | TC-006630 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved | response_check | 3 | 1: 2 (ASSERT) | pending_sme |
| BR17_TS5_TC26 | TC-006632 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved | response_check | 3 | 1: 2 (ASSERT) | pending_sme |
| BR17_TS5_TC27 | TC-006633 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS5_TC28 | TC-006634 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS6 BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS6_TC1 | TC-006635 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS6_TC2 | TC-006637 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS6_TC3 | TC-006638 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS6_TC4 | TC-006639 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS6_TC5 | TC-006641 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS6_TC6 | TC-006642 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS6_TC7 | TC-006646 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS6_TC8 | TC-006647 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS6_TC9 | TC-006648 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS6_TC10 | TC-006649 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS6_TC11 | TC-006650 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS6_TC12 | TC-006651 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR17_TS6_TC13 | TC-006652 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR17_TS6_TC14 | TC-006653 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS6_TC15 | TC-006654 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS6_TC16 | TC-006655 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 3 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS6_TC17 | TC-006656 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR17_TS6_TC18 | TC-006657 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR17_TS6_TC19 | TC-006658 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR17_TS6_TC20 | TC-006659 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS6_TC21 | TC-006661 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS6_TC22 | TC-006662 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS6_TC23 | TC-006663 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS6_TC24 | TC-006665 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS7 BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS7_TC1 | TC-006666 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS7_TC2 | TC-006668 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS7_TC3 | TC-006669 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS7_TC4 | TC-006670 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Customer Name → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS7_TC5 | TC-006672 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS7_TC6 | TC-006673 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Cardholder Language → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS7_TC7 | TC-006677 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved (to confirm) (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS7_TC8 | TC-006678 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = offline_pin → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS7_TC9 | TC-006679 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = online_pin → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS7_TC10 | TC-006680 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with track = 1 → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS7_TC11 | TC-006681 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS7_TC12 | TC-006682 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS7_TC13 | TC-006683 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR17_TS7_TC14 | TC-006684 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR17_TS7_TC15 | TC-006685 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS7_TC16 | TC-006686 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS7_TC17 | TC-006687 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 3 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS7_TC18 | TC-006688 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR17_TS7_TC19 | TC-006689 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR17_TS7_TC20 | TC-006690 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR17_TS7_TC21 | TC-006691 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS7_TC22 | TC-006693 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS7_TC23 | TC-006694 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS7_TC24 | TC-006695 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS7_TC25 | TC-006697 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS8 BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS8_TC1 | TC-006698 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS8_TC2 | TC-006700 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS8_TC3 | TC-006701 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS8_TC4 | TC-006702 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Customer Name → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS8_TC5 | TC-006704 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS8_TC6 | TC-006705 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Cardholder Language → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS8_TC7 | TC-006709 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved (to confirm) (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS8_TC8 | TC-006710 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = offline_pin → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS8_TC9 | TC-006711 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = online_pin → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS8_TC10 | TC-006712 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS8_TC11 | TC-006713 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS8_TC12 | TC-006714 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS8_TC13 | TC-006715 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR17_TS8_TC14 | TC-006716 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR17_TS8_TC15 | TC-006717 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS8_TC16 | TC-006718 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS8_TC17 | TC-006719 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 3 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS8_TC18 | TC-006720 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR17_TS8_TC19 | TC-006721 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR17_TS8_TC20 | TC-006722 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR17_TS8_TC21 | TC-006723 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS8_TC22 | TC-006725 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS8_TC23 | TC-006726 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS8_TC24 | TC-006727 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS8_TC25 | TC-006729 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS9 BUYPASS ATL105 InComm Stored Value Merchandise Return – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS9_TC1 | TC-006730 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR17_TS9_TC2 | TC-006731 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR17_TS9_TC3 | TC-006733 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm) | single_rule_broken | 7 -> U | 1: 0 (ASSERT) ; 2: 1 (FLAG) | pending_sme |

### BR17_TS10 BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS10_TC1 | TC-006734 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS10_TC2 | TC-006735 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS10_TC3 | TC-006736 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS11 BUYPASS ATL105 InComm Stored Value Merchandise Return – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS11_TC1 | TC-006737 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS11_TC2 | TC-006738 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS11_TC3 | TC-006739 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS12 BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS12_TC1 | TC-006740 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS12_TC2 | TC-006741 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS12_TC3 | TC-006742 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS13 BUYPASS ATL105 InComm Stored Value Balance Inquiry – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS13_TC1 | TC-006743 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR17_TS13_TC2 | TC-006744 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR17_TS14 BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS14_TC1 | TC-006746 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS14_TC2 | TC-006747 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS14_TC3 | TC-006748 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS15 BUYPASS ATL105 InComm Stored Value Balance Inquiry – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS15_TC1 | TC-006749 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS15_TC2 | TC-006750 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS15_TC3 | TC-006751 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS16 BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS16_TC1 | TC-006827 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry Required field Terminal Identifier sent empty → declined (support to confirm) | single_rule_broken | Financial Transaction Request | not stated by the spec (FLAG) | pending_sme |
| BR17_TS16_TC2 | TC-006752 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS16_TC3 | TC-006753 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS16_TC4 | TC-006754 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS17 BUYPASS ATL105 InComm Stored Value Account Verification – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS17_TC1 | TC-006755 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification → approved (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS17_TC2 | TC-006756 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | A -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS17_TC3 | TC-006757 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (card issuer declines) → declined (support to confirm) | response_check | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS18 BUYPASS ATL105 InComm Stored Value Account Verification – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS18_TC1 | TC-006758 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Account Verification → approved (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS18_TC2 | TC-006759 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | A -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS18_TC3 | TC-006760 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Account Verification (card issuer declines) → declined (support to confirm) | response_check | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS19 BUYPASS ATL105 InComm Stored Value Account Verification – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS19_TC1 | TC-006761 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Account Verification → approved (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS19_TC2 | TC-006762 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | A -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS19_TC3 | TC-006763 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Account Verification (card issuer declines) → declined (support to confirm) | response_check | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS20 BUYPASS ATL105 InComm Stored Value Account Verification – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS20_TC1 | TC-006764 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification → approved (support to confirm) | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS20_TC2 | TC-006765 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | A -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS20_TC3 | TC-006766 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Account Verification (card issuer declines) → declined (support to confirm) | response_check | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS21 BUYPASS ATL105 InComm Stored Value Activate – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS21_TC1 | TC-006767 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Activate → approved | happy_path | K | 1: approved (any of 0) (INFER) | pending_sme |
| BR17_TS21_TC2 | TC-006768 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved | running_total | K -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR17_TS22 BUYPASS ATL105 InComm Stored Value Activate – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS22_TC1 | TC-006770 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate → approved (support to confirm) | happy_path | K | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS22_TC2 | TC-006771 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | K -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS22_TC3 | TC-006772 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate (card issuer declines) → declined (to confirm) (support to confirm) | response_check | K | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS23 BUYPASS ATL105 InComm Stored Value Activate – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS23_TC1 | TC-006773 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Activate → approved (support to confirm) | happy_path | K | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS23_TC2 | TC-006774 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | K -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS23_TC3 | TC-006775 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Activate (card issuer declines) → declined (to confirm) (support to confirm) | response_check | K | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS24 BUYPASS ATL105 InComm Stored Value Activate – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS24_TC1 | TC-006776 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate → approved (support to confirm) | happy_path | K | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS24_TC2 | TC-006777 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | K -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS24_TC3 | TC-006778 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate (card issuer declines) → declined (to confirm) (support to confirm) | response_check | K | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS25 BUYPASS ATL105 InComm Stored Value Deactivate – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS25_TC1 | TC-006779 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate → approved | happy_path | L | 1: approved (any of 0) (INFER) | pending_sme |
| BR17_TS25_TC2 | TC-006780 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved | running_total | L -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR17_TS26 BUYPASS ATL105 InComm Stored Value Deactivate – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS26_TC1 | TC-006782 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate → approved (support to confirm) | happy_path | L | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS26_TC2 | TC-006783 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | L -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS26_TC3 | TC-006784 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate (card issuer declines) → declined (to confirm) (support to confirm) | response_check | L | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS27 BUYPASS ATL105 InComm Stored Value Deactivate – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS27_TC1 | TC-006785 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Deactivate → approved (support to confirm) | happy_path | L | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS27_TC2 | TC-006786 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | L -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS27_TC3 | TC-006787 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Deactivate (card issuer declines) → declined (to confirm) (support to confirm) | response_check | L | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS28 BUYPASS ATL105 InComm Stored Value Deactivate – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS28_TC1 | TC-006788 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate → approved (support to confirm) | happy_path | L | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS28_TC2 | TC-006789 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | L -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS28_TC3 | TC-006790 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate (card issuer declines) → declined (to confirm) (support to confirm) | response_check | L | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS29 BUYPASS ATL105 InComm Stored Value Balance Merge – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS29_TC1 | TC-006791 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge → approved | happy_path | M | 1: approved (any of 0) (INFER) | pending_sme |
| BR17_TS29_TC2 | TC-006792 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved | running_total | M -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR17_TS30 BUYPASS ATL105 InComm Stored Value Balance Merge – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS30_TC1 | TC-006794 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge → approved (support to confirm) | happy_path | M | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS30_TC2 | TC-006795 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | M -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS30_TC3 | TC-006796 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge (card issuer declines) → declined (support to confirm) | response_check | M | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS31 BUYPASS ATL105 InComm Stored Value Balance Merge – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS31_TC1 | TC-006797 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge → approved (support to confirm) | happy_path | M | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS31_TC2 | TC-006798 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | M -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS31_TC3 | TC-006799 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge (card issuer declines) → declined (support to confirm) | response_check | M | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS32 BUYPASS ATL105 InComm Stored Value Balance Merge – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS32_TC1 | TC-006800 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge → approved (support to confirm) | happy_path | M | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS32_TC2 | TC-006801 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | M -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS32_TC3 | TC-006802 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge (card issuer declines) → declined (support to confirm) | response_check | M | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS33 BUYPASS ATL105 InComm Stored Value Replace Card – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS33_TC1 | TC-006828 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card Terminal Identifier one byte over its documented maximum length (22) → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR17_TS33_TC2 | TC-006803 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card → approved | happy_path | N | 1: approved (any of 0) (INFER) | pending_sme |
| BR17_TS33_TC3 | TC-006804 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved | running_total | N -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR17_TS34 BUYPASS ATL105 InComm Stored Value Replace Card – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS34_TC1 | TC-006806 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card → approved (support to confirm) | happy_path | N | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS34_TC2 | TC-006807 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | N -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS34_TC3 | TC-006808 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card (card issuer declines) → declined (support to confirm) | response_check | N | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS35 BUYPASS ATL105 InComm Stored Value Replace Card – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS35_TC1 | TC-006809 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Replace Card → approved (support to confirm) | happy_path | N | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS35_TC2 | TC-006810 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | N -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS35_TC3 | TC-006811 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Replace Card (card issuer declines) → declined (support to confirm) | response_check | N | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS36 BUYPASS ATL105 InComm Stored Value Replace Card – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS36_TC1 | TC-006812 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card → approved (support to confirm) | happy_path | N | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS36_TC2 | TC-006813 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | N -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS36_TC3 | TC-006814 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card (card issuer declines) → declined (support to confirm) | response_check | N | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS37 BUYPASS ATL105 InComm Stored Value Recharge Card – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS37_TC1 | TC-006815 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card → approved | happy_path | Q | 1: approved (any of 0) (INFER) | pending_sme |
| BR17_TS37_TC2 | TC-006816 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved | running_total | Q -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR17_TS38 BUYPASS ATL105 InComm Stored Value Recharge Card – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS38_TC1 | TC-006818 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card → approved (support to confirm) | happy_path | Q | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS38_TC2 | TC-006819 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | Q -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS38_TC3 | TC-006820 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card (card issuer declines) → declined (to confirm) (support to confirm) | response_check | Q | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS39 BUYPASS ATL105 InComm Stored Value Recharge Card – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS39_TC1 | TC-006821 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card → approved (support to confirm) | happy_path | Q | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS39_TC2 | TC-006822 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | Q -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS39_TC3 | TC-006823 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card (card issuer declines) → declined (to confirm) (support to confirm) | response_check | Q | 1: not stated by the spec (FLAG) | pending_sme |

### BR17_TS40 BUYPASS ATL105 InComm Stored Value Recharge Card – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR17_TS40_TC1 | TC-006824 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card → approved (support to confirm) | happy_path | Q | 1: not stated by the spec (FLAG) | pending_sme |
| BR17_TS40_TC2 | TC-006825 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | Q -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR17_TS40_TC3 | TC-006826 | BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card (card issuer declines) → declined (to confirm) (support to confirm) | response_check | Q | 1: not stated by the spec (FLAG) | pending_sme |

## Scenarios without test cases

- BR17_TS41 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Magnetic Stripe
- BR17_TS42 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe
- BR17_TS43 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed
- BR17_TS44 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device
- BR17_TS45 BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe
- BR17_TS46 BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe
- BR17_TS47 BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed
- BR17_TS48 BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device
- BR17_TS49 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Magnetic Stripe
- BR17_TS50 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe
- BR17_TS51 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed
- BR17_TS52 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device
- BR17_TS53 BUYPASS ATL105 InComm Stored Value Merchandise Return – Magnetic Stripe
- BR17_TS54 BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Magnetic Stripe
- BR17_TS55 BUYPASS ATL105 InComm Stored Value Merchandise Return – Manual / Keyed
- BR17_TS56 BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Mobile Commerce Device
- BR17_TS57 BUYPASS ATL105 InComm Stored Value Balance Inquiry – Magnetic Stripe
- BR17_TS58 BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Magnetic Stripe
- BR17_TS59 BUYPASS ATL105 InComm Stored Value Balance Inquiry – Manual / Keyed
- BR17_TS60 BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Mobile Commerce Device
- BR17_TS61 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Magnetic Stripe
- BR17_TS62 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe
- BR17_TS63 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed
- BR17_TS64 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device
- BR17_TS65 BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe
- BR17_TS66 BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe
- BR17_TS67 BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed
- BR17_TS68 BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device
- BR17_TS69 BUYPASS ATL105 InComm Stored Value Merchandise Return – Magnetic Stripe
- BR17_TS70 BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Magnetic Stripe
- BR17_TS71 BUYPASS ATL105 InComm Stored Value Merchandise Return – Manual / Keyed
- BR17_TS72 BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Mobile Commerce Device
- BR17_TS73 BUYPASS ATL105 InComm Stored Value Balance Inquiry – Magnetic Stripe
- BR17_TS74 BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Magnetic Stripe
- BR17_TS75 BUYPASS ATL105 InComm Stored Value Balance Inquiry – Manual / Keyed
- BR17_TS76 BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Mobile Commerce Device
- BR17_TS77 BUYPASS ATL105 InComm Stored Value Account Verification – Magnetic Stripe
- BR17_TS78 BUYPASS ATL105 InComm Stored Value Account Verification – Contactless Magnetic Stripe
- BR17_TS79 BUYPASS ATL105 InComm Stored Value Account Verification – Manual / Keyed
- BR17_TS80 BUYPASS ATL105 InComm Stored Value Account Verification – Contactless Mobile Commerce Device
- BR17_TS81 BUYPASS ATL105 InComm Stored Value Activate – Magnetic Stripe
- BR17_TS82 BUYPASS ATL105 InComm Stored Value Activate – Contactless Magnetic Stripe
- BR17_TS83 BUYPASS ATL105 InComm Stored Value Activate – Manual / Keyed
- BR17_TS84 BUYPASS ATL105 InComm Stored Value Activate – Contactless Mobile Commerce Device
- BR17_TS85 BUYPASS ATL105 InComm Stored Value Deactivate – Magnetic Stripe
- BR17_TS86 BUYPASS ATL105 InComm Stored Value Deactivate – Contactless Magnetic Stripe
- BR17_TS87 BUYPASS ATL105 InComm Stored Value Deactivate – Manual / Keyed
- BR17_TS88 BUYPASS ATL105 InComm Stored Value Deactivate – Contactless Mobile Commerce Device
- BR17_TS89 BUYPASS ATL105 InComm Stored Value Balance Merge – Magnetic Stripe
- BR17_TS90 BUYPASS ATL105 InComm Stored Value Balance Merge – Contactless Magnetic Stripe
- BR17_TS91 BUYPASS ATL105 InComm Stored Value Balance Merge – Manual / Keyed
- BR17_TS92 BUYPASS ATL105 InComm Stored Value Balance Merge – Contactless Mobile Commerce Device
- BR17_TS93 BUYPASS ATL105 InComm Stored Value Replace Card – Magnetic Stripe
- BR17_TS94 BUYPASS ATL105 InComm Stored Value Replace Card – Contactless Magnetic Stripe
- BR17_TS95 BUYPASS ATL105 InComm Stored Value Replace Card – Manual / Keyed
- BR17_TS96 BUYPASS ATL105 InComm Stored Value Replace Card – Contactless Mobile Commerce Device
- BR17_TS97 BUYPASS ATL105 InComm Stored Value Recharge Card – Magnetic Stripe
- BR17_TS98 BUYPASS ATL105 InComm Stored Value Recharge Card – Contactless Magnetic Stripe
- BR17_TS99 BUYPASS ATL105 InComm Stored Value Recharge Card – Manual / Keyed
- BR17_TS100 BUYPASS ATL105 InComm Stored Value Recharge Card – Contactless Mobile Commerce Device
- BR17_TS101 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Magnetic Stripe
- BR17_TS102 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe
- BR17_TS103 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed
- BR17_TS104 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device
- BR17_TS105 BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe
- BR17_TS106 BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe
- BR17_TS107 BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed
- BR17_TS108 BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device
- BR17_TS109 BUYPASS ATL105 InComm Stored Value Merchandise Return – Magnetic Stripe
- BR17_TS110 BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Magnetic Stripe
- BR17_TS111 BUYPASS ATL105 InComm Stored Value Merchandise Return – Manual / Keyed
- BR17_TS112 BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Mobile Commerce Device
- BR17_TS113 BUYPASS ATL105 InComm Stored Value Balance Inquiry – Magnetic Stripe
- BR17_TS114 BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Magnetic Stripe
- BR17_TS115 BUYPASS ATL105 InComm Stored Value Balance Inquiry – Manual / Keyed
- BR17_TS116 BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Mobile Commerce Device
- BR17_TS117 BUYPASS ATL105 InComm Stored Value Account Verification – Magnetic Stripe
- BR17_TS118 BUYPASS ATL105 InComm Stored Value Account Verification – Contactless Magnetic Stripe
- BR17_TS119 BUYPASS ATL105 InComm Stored Value Account Verification – Manual / Keyed
- BR17_TS120 BUYPASS ATL105 InComm Stored Value Account Verification – Contactless Mobile Commerce Device
- BR17_TS121 BUYPASS ATL105 InComm Stored Value Activate – Magnetic Stripe
- BR17_TS122 BUYPASS ATL105 InComm Stored Value Activate – Contactless Magnetic Stripe
- BR17_TS123 BUYPASS ATL105 InComm Stored Value Activate – Manual / Keyed
- BR17_TS124 BUYPASS ATL105 InComm Stored Value Activate – Contactless Mobile Commerce Device
- BR17_TS125 BUYPASS ATL105 InComm Stored Value Deactivate – Magnetic Stripe
- BR17_TS126 BUYPASS ATL105 InComm Stored Value Deactivate – Contactless Magnetic Stripe
- BR17_TS127 BUYPASS ATL105 InComm Stored Value Deactivate – Manual / Keyed
- BR17_TS128 BUYPASS ATL105 InComm Stored Value Deactivate – Contactless Mobile Commerce Device
- BR17_TS129 BUYPASS ATL105 InComm Stored Value Balance Merge – Magnetic Stripe
- BR17_TS130 BUYPASS ATL105 InComm Stored Value Balance Merge – Contactless Magnetic Stripe
- BR17_TS131 BUYPASS ATL105 InComm Stored Value Balance Merge – Manual / Keyed
- BR17_TS132 BUYPASS ATL105 InComm Stored Value Balance Merge – Contactless Mobile Commerce Device
- BR17_TS133 BUYPASS ATL105 InComm Stored Value Replace Card – Magnetic Stripe
- BR17_TS134 BUYPASS ATL105 InComm Stored Value Replace Card – Contactless Magnetic Stripe
- BR17_TS135 BUYPASS ATL105 InComm Stored Value Replace Card – Manual / Keyed
- BR17_TS136 BUYPASS ATL105 InComm Stored Value Replace Card – Contactless Mobile Commerce Device
- BR17_TS137 BUYPASS ATL105 InComm Stored Value Recharge Card – Magnetic Stripe
- BR17_TS138 BUYPASS ATL105 InComm Stored Value Recharge Card – Contactless Magnetic Stripe
- BR17_TS139 BUYPASS ATL105 InComm Stored Value Recharge Card – Manual / Keyed
- BR17_TS140 BUYPASS ATL105 InComm Stored Value Recharge Card – Contactless Mobile Commerce Device
- BR17_TS141 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Magnetic Stripe
- BR17_TS142 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe
- BR17_TS143 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed
- BR17_TS144 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device
- BR17_TS145 BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe
- BR17_TS146 BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe
- BR17_TS147 BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed
- BR17_TS148 BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device
- BR17_TS149 BUYPASS ATL105 InComm Stored Value Merchandise Return – Magnetic Stripe
- BR17_TS150 BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Magnetic Stripe
- BR17_TS151 BUYPASS ATL105 InComm Stored Value Merchandise Return – Manual / Keyed
- BR17_TS152 BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Mobile Commerce Device
- BR17_TS153 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Magnetic Stripe
- BR17_TS154 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe
- BR17_TS155 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed
- BR17_TS156 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device
- BR17_TS157 BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe
- BR17_TS158 BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe
- BR17_TS159 BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed
- BR17_TS160 BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device
- BR17_TS161 BUYPASS ATL105 InComm Stored Value Merchandise Return – Magnetic Stripe
- BR17_TS162 BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Magnetic Stripe
- BR17_TS163 BUYPASS ATL105 InComm Stored Value Merchandise Return – Manual / Keyed
- BR17_TS164 BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Mobile Commerce Device
- BR17_TS165 BUYPASS ATL105 InComm Stored Value Balance Inquiry – Magnetic Stripe
- BR17_TS166 BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Magnetic Stripe
- BR17_TS167 BUYPASS ATL105 InComm Stored Value Balance Inquiry – Manual / Keyed
- BR17_TS168 BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Mobile Commerce Device
- BR17_TS169 BUYPASS ATL105 InComm Stored Value Account Verification – Magnetic Stripe
- BR17_TS170 BUYPASS ATL105 InComm Stored Value Account Verification – Contactless Magnetic Stripe
- BR17_TS171 BUYPASS ATL105 InComm Stored Value Account Verification – Manual / Keyed
- BR17_TS172 BUYPASS ATL105 InComm Stored Value Account Verification – Contactless Mobile Commerce Device
- BR17_TS173 BUYPASS ATL105 InComm Stored Value Activate – Magnetic Stripe
- BR17_TS174 BUYPASS ATL105 InComm Stored Value Activate – Contactless Magnetic Stripe
- BR17_TS175 BUYPASS ATL105 InComm Stored Value Activate – Manual / Keyed
- BR17_TS176 BUYPASS ATL105 InComm Stored Value Activate – Contactless Mobile Commerce Device
- BR17_TS177 BUYPASS ATL105 InComm Stored Value Deactivate – Magnetic Stripe
- BR17_TS178 BUYPASS ATL105 InComm Stored Value Deactivate – Contactless Magnetic Stripe
- BR17_TS179 BUYPASS ATL105 InComm Stored Value Deactivate – Manual / Keyed
- BR17_TS180 BUYPASS ATL105 InComm Stored Value Deactivate – Contactless Mobile Commerce Device
- BR17_TS181 BUYPASS ATL105 InComm Stored Value Balance Merge – Magnetic Stripe
- BR17_TS182 BUYPASS ATL105 InComm Stored Value Balance Merge – Contactless Magnetic Stripe
- BR17_TS183 BUYPASS ATL105 InComm Stored Value Balance Merge – Manual / Keyed
- BR17_TS184 BUYPASS ATL105 InComm Stored Value Balance Merge – Contactless Mobile Commerce Device
- BR17_TS185 BUYPASS ATL105 InComm Stored Value Replace Card – Magnetic Stripe
- BR17_TS186 BUYPASS ATL105 InComm Stored Value Replace Card – Contactless Magnetic Stripe
- BR17_TS187 BUYPASS ATL105 InComm Stored Value Replace Card – Manual / Keyed
- BR17_TS188 BUYPASS ATL105 InComm Stored Value Replace Card – Contactless Mobile Commerce Device
- BR17_TS189 BUYPASS ATL105 InComm Stored Value Recharge Card – Magnetic Stripe
- BR17_TS190 BUYPASS ATL105 InComm Stored Value Recharge Card – Contactless Magnetic Stripe
- BR17_TS191 BUYPASS ATL105 InComm Stored Value Recharge Card – Manual / Keyed
- BR17_TS192 BUYPASS ATL105 InComm Stored Value Recharge Card – Contactless Mobile Commerce Device
- BR17_TS193 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Magnetic Stripe
- BR17_TS194 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Magnetic Stripe
- BR17_TS195 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Manual / Keyed
- BR17_TS196 BUYPASS ATL105 InComm Stored Value Purchase/Capture – Contactless Mobile Commerce Device
- BR17_TS197 BUYPASS ATL105 InComm Stored Value Authorization Only – Magnetic Stripe
- BR17_TS198 BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Magnetic Stripe
- BR17_TS199 BUYPASS ATL105 InComm Stored Value Authorization Only – Manual / Keyed
- BR17_TS200 BUYPASS ATL105 InComm Stored Value Authorization Only – Contactless Mobile Commerce Device
- BR17_TS201 BUYPASS ATL105 InComm Stored Value Merchandise Return – Magnetic Stripe
- BR17_TS202 BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Magnetic Stripe
- BR17_TS203 BUYPASS ATL105 InComm Stored Value Merchandise Return – Manual / Keyed
- BR17_TS204 BUYPASS ATL105 InComm Stored Value Merchandise Return – Contactless Mobile Commerce Device
- BR17_TS205 BUYPASS ATL105 InComm Stored Value Balance Inquiry – Magnetic Stripe
- BR17_TS206 BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Magnetic Stripe
- BR17_TS207 BUYPASS ATL105 InComm Stored Value Balance Inquiry – Manual / Keyed
- BR17_TS208 BUYPASS ATL105 InComm Stored Value Balance Inquiry – Contactless Mobile Commerce Device
- BR17_TS209 BUYPASS ATL105 InComm Stored Value Account Verification – Magnetic Stripe
- BR17_TS210 BUYPASS ATL105 InComm Stored Value Account Verification – Contactless Magnetic Stripe
- BR17_TS211 BUYPASS ATL105 InComm Stored Value Account Verification – Manual / Keyed
- BR17_TS212 BUYPASS ATL105 InComm Stored Value Account Verification – Contactless Mobile Commerce Device
- BR17_TS213 BUYPASS ATL105 InComm Stored Value Activate – Magnetic Stripe
- BR17_TS214 BUYPASS ATL105 InComm Stored Value Activate – Contactless Magnetic Stripe
- BR17_TS215 BUYPASS ATL105 InComm Stored Value Activate – Manual / Keyed
- BR17_TS216 BUYPASS ATL105 InComm Stored Value Activate – Contactless Mobile Commerce Device
- BR17_TS217 BUYPASS ATL105 InComm Stored Value Deactivate – Magnetic Stripe
- BR17_TS218 BUYPASS ATL105 InComm Stored Value Deactivate – Contactless Magnetic Stripe
- BR17_TS219 BUYPASS ATL105 InComm Stored Value Deactivate – Manual / Keyed
- BR17_TS220 BUYPASS ATL105 InComm Stored Value Deactivate – Contactless Mobile Commerce Device
- BR17_TS221 BUYPASS ATL105 InComm Stored Value Balance Merge – Magnetic Stripe
- BR17_TS222 BUYPASS ATL105 InComm Stored Value Balance Merge – Contactless Magnetic Stripe
- BR17_TS223 BUYPASS ATL105 InComm Stored Value Balance Merge – Manual / Keyed
- BR17_TS224 BUYPASS ATL105 InComm Stored Value Balance Merge – Contactless Mobile Commerce Device
- BR17_TS225 BUYPASS ATL105 InComm Stored Value Replace Card – Magnetic Stripe
- BR17_TS226 BUYPASS ATL105 InComm Stored Value Replace Card – Contactless Magnetic Stripe
- BR17_TS227 BUYPASS ATL105 InComm Stored Value Replace Card – Manual / Keyed
- BR17_TS228 BUYPASS ATL105 InComm Stored Value Replace Card – Contactless Mobile Commerce Device
- BR17_TS229 BUYPASS ATL105 InComm Stored Value Recharge Card – Magnetic Stripe
- BR17_TS230 BUYPASS ATL105 InComm Stored Value Recharge Card – Contactless Magnetic Stripe
- BR17_TS231 BUYPASS ATL105 InComm Stored Value Recharge Card – Manual / Keyed
- BR17_TS232 BUYPASS ATL105 InComm Stored Value Recharge Card – Contactless Mobile Commerce Device

## Planned but not generated

- BR17_TS1 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR17_TS1 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR17_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 111 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS2 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR17_TS2 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR17_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 110 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS3 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR17_TS3 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR17_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 111 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS4 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR17_TS4 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR17_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 111 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 66 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 72 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 71 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 72 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS9 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR17_TS9 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR17_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS10 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR17_TS10 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR17_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 126 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS11 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR17_TS11 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR17_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 126 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS12 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR17_TS12 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR17_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 126 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS13 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR17_TS13 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR17_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 127 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS14 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR17_TS14 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR17_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 127 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS15 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR17_TS15 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR17_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 127 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS16 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR17_TS16 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR17_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 127 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS17 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR17_TS17 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR17_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 126 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS18 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR17_TS18 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR17_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 126 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS19 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR17_TS19 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR17_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 126 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS20 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR17_TS20 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not ACCOUNT_VERIFICATION
- BR17_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 126 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS21 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_ACTIVATION
- BR17_TS21 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_ACTIVATION
- BR17_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 127 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS22 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_ACTIVATION
- BR17_TS22 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_ACTIVATION
- BR17_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 127 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS23 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_ACTIVATION
- BR17_TS23 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_ACTIVATION
- BR17_TS23 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS23 : TEMPLATE_NOT_FOR_SCENARIO: 127 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS24 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_ACTIVATION
- BR17_TS24 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_ACTIVATION
- BR17_TS24 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS24 : TEMPLATE_NOT_FOR_SCENARIO: 127 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS25 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_DEACTIVATION
- BR17_TS25 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_DEACTIVATION
- BR17_TS25 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS25 : TEMPLATE_NOT_FOR_SCENARIO: 127 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS26 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_DEACTIVATION
- BR17_TS26 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_DEACTIVATION
- BR17_TS26 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS26 : TEMPLATE_NOT_FOR_SCENARIO: 127 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS27 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_DEACTIVATION
- BR17_TS27 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_DEACTIVATION
- BR17_TS27 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS27 : TEMPLATE_NOT_FOR_SCENARIO: 127 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS28 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_DEACTIVATION
- BR17_TS28 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_DEACTIVATION
- BR17_TS28 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS28 : TEMPLATE_NOT_FOR_SCENARIO: 127 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS29 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_BALANCE_MERGE
- BR17_TS29 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_BALANCE_MERGE
- BR17_TS29 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS29 : TEMPLATE_NOT_FOR_SCENARIO: 127 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS30 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_BALANCE_MERGE
- BR17_TS30 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_BALANCE_MERGE
- BR17_TS30 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS30 : TEMPLATE_NOT_FOR_SCENARIO: 127 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS31 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_BALANCE_MERGE
- BR17_TS31 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_BALANCE_MERGE
- BR17_TS31 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS31 : TEMPLATE_NOT_FOR_SCENARIO: 127 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS32 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_BALANCE_MERGE
- BR17_TS32 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_BALANCE_MERGE
- BR17_TS32 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS32 : TEMPLATE_NOT_FOR_SCENARIO: 127 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS33 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_REPLACE_CARD
- BR17_TS33 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_REPLACE_CARD
- BR17_TS33 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS33 : TEMPLATE_NOT_FOR_SCENARIO: 127 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS34 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_REPLACE_CARD
- BR17_TS34 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_REPLACE_CARD
- BR17_TS34 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS34 : TEMPLATE_NOT_FOR_SCENARIO: 127 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS35 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_REPLACE_CARD
- BR17_TS35 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_REPLACE_CARD
- BR17_TS35 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS35 : TEMPLATE_NOT_FOR_SCENARIO: 127 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS36 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_REPLACE_CARD
- BR17_TS36 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_REPLACE_CARD
- BR17_TS36 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS36 : TEMPLATE_NOT_FOR_SCENARIO: 127 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS37 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_RECHARGE
- BR17_TS37 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_RECHARGE
- BR17_TS37 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS37 : TEMPLATE_NOT_FOR_SCENARIO: 127 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS38 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_RECHARGE
- BR17_TS38 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_RECHARGE
- BR17_TS38 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS38 : TEMPLATE_NOT_FOR_SCENARIO: 127 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS39 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_RECHARGE
- BR17_TS39 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_RECHARGE
- BR17_TS39 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS39 : TEMPLATE_NOT_FOR_SCENARIO: 127 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS40 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_RECHARGE
- BR17_TS40 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_RECHARGE
- BR17_TS40 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS40 : TEMPLATE_NOT_FOR_SCENARIO: 127 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS41 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR17_TS41 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR17_TS41 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS41 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS42 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR17_TS42 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR17_TS42 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS42 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS43 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR17_TS43 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR17_TS43 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS43 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS44 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR17_TS44 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR17_TS44 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS44 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS45 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR17_TS45 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR17_TS45 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS45 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS46 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR17_TS46 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR17_TS46 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS46 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS47 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR17_TS47 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR17_TS47 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS47 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS48 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR17_TS48 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR17_TS48 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS48 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS49 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR17_TS49 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR17_TS49 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS49 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS50 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR17_TS50 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR17_TS50 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS50 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS51 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR17_TS51 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR17_TS51 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS51 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS52 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR17_TS52 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR17_TS52 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS52 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS53 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR17_TS53 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR17_TS53 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS53 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS54 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR17_TS54 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR17_TS54 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS54 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS55 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR17_TS55 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR17_TS55 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS55 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS56 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR17_TS56 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR17_TS56 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS56 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS57 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR17_TS57 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR17_TS57 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS57 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS58 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR17_TS58 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR17_TS58 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS58 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS59 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR17_TS59 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR17_TS59 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS59 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS60 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR17_TS60 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR17_TS60 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS60 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS141 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR17_TS141 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR17_TS141 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS141 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS142 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR17_TS142 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR17_TS142 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS142 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS143 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR17_TS143 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR17_TS143 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS143 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS144 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR17_TS144 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR17_TS144 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS144 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS145 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR17_TS145 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR17_TS145 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS145 : TEMPLATE_NOT_FOR_SCENARIO: 14 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS146 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR17_TS146 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR17_TS146 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS146 : TEMPLATE_NOT_FOR_SCENARIO: 14 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS147 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR17_TS147 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR17_TS147 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS147 : TEMPLATE_NOT_FOR_SCENARIO: 14 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS148 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR17_TS148 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR17_TS148 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS148 : TEMPLATE_NOT_FOR_SCENARIO: 14 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS149 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR17_TS149 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR17_TS149 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS149 : TEMPLATE_NOT_FOR_SCENARIO: 20 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS150 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR17_TS150 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR17_TS150 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS150 : TEMPLATE_NOT_FOR_SCENARIO: 20 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS151 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR17_TS151 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR17_TS151 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS151 : TEMPLATE_NOT_FOR_SCENARIO: 20 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS152 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR17_TS152 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR17_TS152 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR17_TS152 : TEMPLATE_NOT_FOR_SCENARIO: 20 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR17_TS61 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS62 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS63 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS64 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS65 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS66 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS67 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS68 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS69 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS70 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS71 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS72 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS73 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS74 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS75 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS76 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS77 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS78 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS79 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS80 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS81 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS82 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS83 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS84 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS85 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS86 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS87 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS88 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS89 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS90 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS91 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS92 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS93 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS94 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS95 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS96 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS97 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS98 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS99 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS100 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS101 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS102 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS103 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS104 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS105 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS106 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS107 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS108 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS109 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS110 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS111 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS112 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS113 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS114 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS115 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS116 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS117 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS118 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS119 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS120 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS121 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS122 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS123 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS124 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS125 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS126 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS127 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS128 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS129 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS130 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS131 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS132 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS133 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS134 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS135 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS136 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS137 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS138 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS139 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS140 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS153 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS154 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS155 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS156 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS157 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS158 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS159 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS160 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS161 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS162 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS163 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS164 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS165 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS166 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS167 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS168 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS169 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS170 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS171 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS172 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS173 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS174 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS175 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS176 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS177 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS178 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS179 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS180 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS181 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS182 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS183 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS184 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS185 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS186 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS187 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS188 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS189 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS190 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS191 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS192 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS193 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS194 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS195 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS196 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS197 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS198 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS199 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS200 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS201 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS202 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS203 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS204 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS205 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS206 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS207 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS208 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS209 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS210 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS211 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS212 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS213 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS214 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS215 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS216 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS217 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS218 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS219 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS220 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS221 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS222 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS223 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS224 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS225 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS226 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS227 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS228 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS229 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS230 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS231 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR17_TS232 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

12 of 12 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (32)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-RETURN-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-RETURN-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-INCOMM-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |

## Validation findings

- T3_entry_lifecycle: TC-006556 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006557 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006558 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006558 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006559 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006560 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006560 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006560 step 4: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006561 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006562 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006616 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006617 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006618 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006618 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006619 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006619 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006620 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006621 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006623 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006623 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006624 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006625 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006628 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-006712 step 1: required Segment 123 not populated
- T3_entry_lifecycle: TC-006733 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
