# Test cases - BR24 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value

Build `full-atl105-8fd189e40c`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 212 |
| Test cases | 228 |
| By status | pending_sme: 228 |
| By polarity | Positive: 187, Negative: 41 |
| Verification | PASS: 228 |
| Verification level | PASS: 223, PASS_WITH_ADVISORIES: 5 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 189, ASSERT: 19, INFER: 20 |
| Scenarios with test cases | 36 / 212 |
| Validation | 25 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 63 |
| valid_flow Valid flow | 36 |
| fault_recovery Fault / recovery | 8 |
| idempotency_retry Idempotency / duplicate / retry | 4 |
| running_total Running total / state | 52 |
| response_check Response / oracle check | 39 |
| decision_table Decision table | 17 |
| invalid_transition Invalid state transition | 4 |
| single_rule_broken Single rule broken | 5 |

## BR24 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value


### BR24_TS1 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS1_TC1 | TC-008686 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR24_TS1_TC2 | TC-008687 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR24_TS1_TC3 | TC-008688 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR24_TS1_TC4 | TC-008689 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR24_TS1_TC5 | TC-008690 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR24_TS1_TC6 | TC-008691 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR24_TS1_TC7 | TC-008692 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR24_TS1_TC8 | TC-008693 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR24_TS1_TC9 | TC-008694 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR24_TS1_TC10 | TC-008695 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR24_TS2 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS2_TC1 | TC-008697 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS2_TC2 | TC-008698 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS2_TC3 | TC-008699 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS2_TC4 | TC-008700 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS2_TC5 | TC-008701 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR24_TS2_TC6 | TC-008702 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS2_TC7 | TC-008703 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR24_TS2_TC8 | TC-008704 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR24_TS2_TC9 | TC-008705 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR24_TS2_TC10 | TC-008706 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS2_TC11 | TC-008708 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS3 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS3_TC1 | TC-008709 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS3_TC2 | TC-008710 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS3_TC3 | TC-008711 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS3_TC4 | TC-008712 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS3_TC5 | TC-008713 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR24_TS3_TC6 | TC-008714 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS3_TC7 | TC-008715 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR24_TS3_TC8 | TC-008716 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR24_TS3_TC9 | TC-008717 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR24_TS3_TC10 | TC-008718 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS3_TC11 | TC-008719 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS4 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS4_TC1 | TC-008720 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS4_TC2 | TC-008721 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS4_TC3 | TC-008722 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS4_TC4 | TC-008723 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS4_TC5 | TC-008724 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR24_TS4_TC6 | TC-008725 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS4_TC7 | TC-008726 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR24_TS4_TC8 | TC-008727 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR24_TS4_TC9 | TC-008728 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR24_TS4_TC10 | TC-008729 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS4_TC11 | TC-008730 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS5 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS5_TC1 | TC-008731 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR24_TS5_TC2 | TC-008733 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR24_TS5_TC3 | TC-008734 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR24_TS5_TC4 | TC-008735 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR24_TS5_TC5 | TC-008737 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR24_TS5_TC6 | TC-008738 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR24_TS5_TC7 | TC-008742 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 3 | 1: 2 (FLAG) | pending_sme |
| BR24_TS5_TC8 | TC-008743 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm) | decision_table | 3 | 1: 3 (FLAG) | pending_sme |
| BR24_TS5_TC9 | TC-008744 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved | decision_table | 3 | 1: 2 (ASSERT) | pending_sme |
| BR24_TS5_TC10 | TC-008745 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved | decision_table | 3 | 1: 2 (ASSERT) | pending_sme |
| BR24_TS5_TC11 | TC-008746 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 with the table sent) → approved | decision_table | 3 | 1: 2 (ASSERT) | pending_sme |
| BR24_TS5_TC12 | TC-008747 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 without the table) → declined (to confirm) | decision_table | 3 | 1: 1 (FLAG) | pending_sme |
| BR24_TS5_TC13 | TC-008748 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR24_TS5_TC14 | TC-008749 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR24_TS5_TC15 | TC-008750 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR24_TS5_TC16 | TC-008751 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR24_TS5_TC17 | TC-008752 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR24_TS5_TC18 | TC-008753 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR24_TS5_TC19 | TC-008754 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) | valid_flow | 3 -> 3 | 1: F (FLAG) ; 2: 2 (FLAG) | pending_sme |
| BR24_TS5_TC20 | TC-008755 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR24_TS5_TC21 | TC-008756 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR24_TS5_TC22 | TC-008757 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR24_TS5_TC23 | TC-008758 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR24_TS5_TC24 | TC-008760 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR24_TS5_TC25 | TC-008762 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved | response_check | 3 | 1: 2 (ASSERT) | pending_sme |
| BR24_TS5_TC26 | TC-008764 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved | response_check | 3 | 1: 2 (ASSERT) | pending_sme |
| BR24_TS5_TC27 | TC-008765 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS5_TC28 | TC-008766 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS5_TC29 | TC-008767 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS6 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS6_TC1 | TC-008768 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS6_TC2 | TC-008770 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS6_TC3 | TC-008771 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS6_TC4 | TC-008772 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS6_TC5 | TC-008774 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS6_TC6 | TC-008775 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS6_TC7 | TC-008779 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS6_TC8 | TC-008780 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS6_TC9 | TC-008781 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS6_TC10 | TC-008782 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS6_TC11 | TC-008783 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS6_TC12 | TC-008784 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR24_TS6_TC13 | TC-008785 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR24_TS6_TC14 | TC-008786 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS6_TC15 | TC-008787 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS6_TC16 | TC-008788 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 3 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS6_TC17 | TC-008789 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR24_TS6_TC18 | TC-008790 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR24_TS6_TC19 | TC-008791 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR24_TS6_TC20 | TC-008792 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS6_TC21 | TC-008794 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS6_TC22 | TC-008795 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS6_TC23 | TC-008796 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS6_TC24 | TC-008798 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS7 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS7_TC1 | TC-008799 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS7_TC2 | TC-008801 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS7_TC3 | TC-008802 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS7_TC4 | TC-008803 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Customer Name → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS7_TC5 | TC-008805 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS7_TC6 | TC-008806 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Cardholder Language → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS7_TC7 | TC-008810 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved (to confirm) (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS7_TC8 | TC-008811 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = offline_pin → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS7_TC9 | TC-008812 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = online_pin → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS7_TC10 | TC-008813 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with track = 1 → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS7_TC11 | TC-008814 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS7_TC12 | TC-008815 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS7_TC13 | TC-008816 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR24_TS7_TC14 | TC-008817 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR24_TS7_TC15 | TC-008818 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS7_TC16 | TC-008819 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS7_TC17 | TC-008820 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 3 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS7_TC18 | TC-008821 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR24_TS7_TC19 | TC-008822 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR24_TS7_TC20 | TC-008823 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR24_TS7_TC21 | TC-008824 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS7_TC22 | TC-008826 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS7_TC23 | TC-008827 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS7_TC24 | TC-008828 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS7_TC25 | TC-008830 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS8 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS8_TC1 | TC-008948 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Prompt Code one byte over its documented maximum length (4) → declined (support to confirm) | single_rule_broken | Financial Transaction Request | not stated by the spec (FLAG) | pending_sme |
| BR24_TS8_TC2 | TC-008831 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS8_TC3 | TC-008833 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS8_TC4 | TC-008834 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS8_TC5 | TC-008835 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Customer Name → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS8_TC6 | TC-008837 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS8_TC7 | TC-008838 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Cardholder Language → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS8_TC8 | TC-008842 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved (to confirm) (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS8_TC9 | TC-008843 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = offline_pin → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS8_TC10 | TC-008844 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = online_pin → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS8_TC11 | TC-008845 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS8_TC12 | TC-008846 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS8_TC13 | TC-008847 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS8_TC14 | TC-008848 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR24_TS8_TC15 | TC-008849 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR24_TS8_TC16 | TC-008850 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS8_TC17 | TC-008851 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS8_TC18 | TC-008852 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 3 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS8_TC19 | TC-008853 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR24_TS8_TC20 | TC-008854 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR24_TS8_TC21 | TC-008855 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR24_TS8_TC22 | TC-008856 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS8_TC23 | TC-008858 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS8_TC24 | TC-008859 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS8_TC25 | TC-008860 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS8_TC26 | TC-008862 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS9 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS9_TC1 | TC-008863 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR24_TS9_TC2 | TC-008864 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR24_TS9_TC3 | TC-008866 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm) | single_rule_broken | 7 -> U | 1: 0 (ASSERT) ; 2: 1 (FLAG) | pending_sme |

### BR24_TS10 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS10_TC1 | TC-008867 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS10_TC2 | TC-008868 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS10_TC3 | TC-008869 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS11 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS11_TC1 | TC-008870 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS11_TC2 | TC-008871 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS11_TC3 | TC-008872 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS12 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS12_TC1 | TC-008873 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS12_TC2 | TC-008874 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS12_TC3 | TC-008875 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS13 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Inquiry – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS13_TC1 | TC-008876 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR24_TS13_TC2 | TC-008877 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR24_TS14 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Inquiry – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS14_TC1 | TC-008879 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS14_TC2 | TC-008880 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS14_TC3 | TC-008881 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS15 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Inquiry – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS15_TC1 | TC-008882 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS15_TC2 | TC-008883 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS15_TC3 | TC-008884 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS16 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Inquiry – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS16_TC1 | TC-008885 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS16_TC2 | TC-008886 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS16_TC3 | TC-008887 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS17 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Activate – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS17_TC1 | TC-008888 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Activate → approved | happy_path | K | 1: approved (any of 0) (INFER) | pending_sme |
| BR24_TS17_TC2 | TC-008889 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved | running_total | K -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR24_TS18 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Activate – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS18_TC1 | TC-008891 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate → approved (support to confirm) | happy_path | K | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS18_TC2 | TC-008892 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | K -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS18_TC3 | TC-008893 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate (card issuer declines) → declined (to confirm) (support to confirm) | response_check | K | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS19 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Activate – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS19_TC1 | TC-008894 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Activate → approved (support to confirm) | happy_path | K | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS19_TC2 | TC-008895 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | K -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS19_TC3 | TC-008896 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Activate (card issuer declines) → declined (to confirm) (support to confirm) | response_check | K | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS20 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Activate – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS20_TC1 | TC-008897 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate → approved (support to confirm) | happy_path | K | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS20_TC2 | TC-008898 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | K -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS20_TC3 | TC-008899 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate (card issuer declines) → declined (to confirm) (support to confirm) | response_check | K | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS21 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Deactivate – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS21_TC1 | TC-008900 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate → approved | happy_path | L | 1: approved (any of 0) (INFER) | pending_sme |
| BR24_TS21_TC2 | TC-008901 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved | running_total | L -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR24_TS22 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Deactivate – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS22_TC1 | TC-008903 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate → approved (support to confirm) | happy_path | L | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS22_TC2 | TC-008904 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | L -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS22_TC3 | TC-008905 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate (card issuer declines) → declined (to confirm) (support to confirm) | response_check | L | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS23 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Deactivate – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS23_TC1 | TC-008906 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Deactivate → approved (support to confirm) | happy_path | L | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS23_TC2 | TC-008907 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | L -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS23_TC3 | TC-008908 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Deactivate (card issuer declines) → declined (to confirm) (support to confirm) | response_check | L | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS24 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Deactivate – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS24_TC1 | TC-008909 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate → approved (support to confirm) | happy_path | L | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS24_TC2 | TC-008910 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | L -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS24_TC3 | TC-008911 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate (card issuer declines) → declined (to confirm) (support to confirm) | response_check | L | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS25 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Merge – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS25_TC1 | TC-008912 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge → approved | happy_path | M | 1: approved (any of 0) (INFER) | pending_sme |
| BR24_TS25_TC2 | TC-008913 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved | running_total | M -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR24_TS26 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Merge – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS26_TC1 | TC-008915 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge → approved (support to confirm) | happy_path | M | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS26_TC2 | TC-008916 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | M -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS26_TC3 | TC-008917 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge (card issuer declines) → declined (support to confirm) | response_check | M | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS27 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Merge – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS27_TC1 | TC-008918 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge → approved (support to confirm) | happy_path | M | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS27_TC2 | TC-008919 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | M -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS27_TC3 | TC-008920 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge (card issuer declines) → declined (support to confirm) | response_check | M | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS28 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Merge – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS28_TC1 | TC-008921 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge → approved (support to confirm) | happy_path | M | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS28_TC2 | TC-008922 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | M -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS28_TC3 | TC-008923 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge (card issuer declines) → declined (support to confirm) | response_check | M | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS29 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Replace Card – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS29_TC1 | TC-008950 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card Required field Terminal Identifier omitted → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR24_TS29_TC2 | TC-008924 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card → approved | happy_path | N | 1: approved (any of 0) (INFER) | pending_sme |
| BR24_TS29_TC3 | TC-008925 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved | running_total | N -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR24_TS30 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Replace Card – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS30_TC1 | TC-008927 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card → approved (support to confirm) | happy_path | N | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS30_TC2 | TC-008928 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | N -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS30_TC3 | TC-008929 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card (card issuer declines) → declined (support to confirm) | response_check | N | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS31 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Replace Card – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS31_TC1 | TC-008949 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Replace Card Account Number one byte over its documented maximum length (24) → declined (support to confirm) | single_rule_broken | Financial Transaction Request | not stated by the spec (FLAG) | pending_sme |
| BR24_TS31_TC2 | TC-008930 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Replace Card → approved (support to confirm) | happy_path | N | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS31_TC3 | TC-008931 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | N -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS31_TC4 | TC-008932 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Replace Card (card issuer declines) → declined (support to confirm) | response_check | N | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS32 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Replace Card – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS32_TC1 | TC-008933 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card → approved (support to confirm) | happy_path | N | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS32_TC2 | TC-008934 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | N -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS32_TC3 | TC-008935 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card (card issuer declines) → declined (support to confirm) | response_check | N | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS33 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Recharge Card – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS33_TC1 | TC-008951 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card Required field Terminal Identifier sent empty → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR24_TS33_TC2 | TC-008936 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card → approved | happy_path | Q | 1: approved (any of 0) (INFER) | pending_sme |
| BR24_TS33_TC3 | TC-008937 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved | running_total | Q -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR24_TS34 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Recharge Card – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS34_TC1 | TC-008939 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card → approved (support to confirm) | happy_path | Q | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS34_TC2 | TC-008940 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | Q -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS34_TC3 | TC-008941 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card (card issuer declines) → declined (to confirm) (support to confirm) | response_check | Q | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS35 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Recharge Card – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS35_TC1 | TC-008942 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card → approved (support to confirm) | happy_path | Q | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS35_TC2 | TC-008943 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | Q -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS35_TC3 | TC-008944 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card (card issuer declines) → declined (to confirm) (support to confirm) | response_check | Q | 1: not stated by the spec (FLAG) | pending_sme |

### BR24_TS36 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Recharge Card – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR24_TS36_TC1 | TC-008945 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card → approved (support to confirm) | happy_path | Q | 1: not stated by the spec (FLAG) | pending_sme |
| BR24_TS36_TC2 | TC-008946 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | Q -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR24_TS36_TC3 | TC-008947 | BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card (card issuer declines) → declined (to confirm) (support to confirm) | response_check | Q | 1: not stated by the spec (FLAG) | pending_sme |

## Scenarios without test cases

- BR24_TS37 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Magnetic Stripe
- BR24_TS38 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Contactless Magnetic Stripe
- BR24_TS39 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Manual / Keyed
- BR24_TS40 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Contactless Mobile Commerce Device
- BR24_TS41 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Magnetic Stripe
- BR24_TS42 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Contactless Magnetic Stripe
- BR24_TS43 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Manual / Keyed
- BR24_TS44 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Contactless Mobile Commerce Device
- BR24_TS45 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Magnetic Stripe
- BR24_TS46 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Contactless Magnetic Stripe
- BR24_TS47 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Manual / Keyed
- BR24_TS48 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Contactless Mobile Commerce Device
- BR24_TS49 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Magnetic Stripe
- BR24_TS50 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Contactless Magnetic Stripe
- BR24_TS51 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Manual / Keyed
- BR24_TS52 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Contactless Mobile Commerce Device
- BR24_TS53 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Inquiry – Magnetic Stripe
- BR24_TS54 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Inquiry – Contactless Magnetic Stripe
- BR24_TS55 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Inquiry – Manual / Keyed
- BR24_TS56 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Inquiry – Contactless Mobile Commerce Device
- BR24_TS57 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Magnetic Stripe
- BR24_TS58 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Contactless Magnetic Stripe
- BR24_TS59 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Manual / Keyed
- BR24_TS60 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Contactless Mobile Commerce Device
- BR24_TS61 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Magnetic Stripe
- BR24_TS62 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Contactless Magnetic Stripe
- BR24_TS63 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Manual / Keyed
- BR24_TS64 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Contactless Mobile Commerce Device
- BR24_TS65 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Magnetic Stripe
- BR24_TS66 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Contactless Magnetic Stripe
- BR24_TS67 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Manual / Keyed
- BR24_TS68 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Contactless Mobile Commerce Device
- BR24_TS69 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Inquiry – Magnetic Stripe
- BR24_TS70 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Inquiry – Contactless Magnetic Stripe
- BR24_TS71 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Inquiry – Manual / Keyed
- BR24_TS72 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Inquiry – Contactless Mobile Commerce Device
- BR24_TS73 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Activate – Magnetic Stripe
- BR24_TS74 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Activate – Contactless Magnetic Stripe
- BR24_TS75 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Activate – Manual / Keyed
- BR24_TS76 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Activate – Contactless Mobile Commerce Device
- BR24_TS77 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Deactivate – Magnetic Stripe
- BR24_TS78 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Deactivate – Contactless Magnetic Stripe
- BR24_TS79 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Deactivate – Manual / Keyed
- BR24_TS80 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Deactivate – Contactless Mobile Commerce Device
- BR24_TS81 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Merge – Magnetic Stripe
- BR24_TS82 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Merge – Contactless Magnetic Stripe
- BR24_TS83 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Merge – Manual / Keyed
- BR24_TS84 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Merge – Contactless Mobile Commerce Device
- BR24_TS85 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Replace Card – Magnetic Stripe
- BR24_TS86 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Replace Card – Contactless Magnetic Stripe
- BR24_TS87 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Replace Card – Manual / Keyed
- BR24_TS88 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Replace Card – Contactless Mobile Commerce Device
- BR24_TS89 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Recharge Card – Magnetic Stripe
- BR24_TS90 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Recharge Card – Contactless Magnetic Stripe
- BR24_TS91 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Recharge Card – Manual / Keyed
- BR24_TS92 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Recharge Card – Contactless Mobile Commerce Device
- BR24_TS93 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Magnetic Stripe
- BR24_TS94 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Contactless Magnetic Stripe
- BR24_TS95 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Manual / Keyed
- BR24_TS96 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Contactless Mobile Commerce Device
- BR24_TS97 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Magnetic Stripe
- BR24_TS98 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Contactless Magnetic Stripe
- BR24_TS99 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Manual / Keyed
- BR24_TS100 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Contactless Mobile Commerce Device
- BR24_TS101 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Magnetic Stripe
- BR24_TS102 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Contactless Magnetic Stripe
- BR24_TS103 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Manual / Keyed
- BR24_TS104 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Contactless Mobile Commerce Device
- BR24_TS105 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Inquiry – Magnetic Stripe
- BR24_TS106 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Inquiry – Contactless Magnetic Stripe
- BR24_TS107 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Inquiry – Manual / Keyed
- BR24_TS108 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Inquiry – Contactless Mobile Commerce Device
- BR24_TS109 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Activate – Magnetic Stripe
- BR24_TS110 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Activate – Contactless Magnetic Stripe
- BR24_TS111 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Activate – Manual / Keyed
- BR24_TS112 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Activate – Contactless Mobile Commerce Device
- BR24_TS113 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Deactivate – Magnetic Stripe
- BR24_TS114 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Deactivate – Contactless Magnetic Stripe
- BR24_TS115 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Deactivate – Manual / Keyed
- BR24_TS116 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Deactivate – Contactless Mobile Commerce Device
- BR24_TS117 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Merge – Magnetic Stripe
- BR24_TS118 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Merge – Contactless Magnetic Stripe
- BR24_TS119 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Merge – Manual / Keyed
- BR24_TS120 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Merge – Contactless Mobile Commerce Device
- BR24_TS121 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Replace Card – Magnetic Stripe
- BR24_TS122 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Replace Card – Contactless Magnetic Stripe
- BR24_TS123 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Replace Card – Manual / Keyed
- BR24_TS124 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Replace Card – Contactless Mobile Commerce Device
- BR24_TS125 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Recharge Card – Magnetic Stripe
- BR24_TS126 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Recharge Card – Contactless Magnetic Stripe
- BR24_TS127 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Recharge Card – Manual / Keyed
- BR24_TS128 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Recharge Card – Contactless Mobile Commerce Device
- BR24_TS129 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Magnetic Stripe
- BR24_TS130 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Contactless Magnetic Stripe
- BR24_TS131 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Manual / Keyed
- BR24_TS132 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Contactless Mobile Commerce Device
- BR24_TS133 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Magnetic Stripe
- BR24_TS134 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Contactless Magnetic Stripe
- BR24_TS135 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Manual / Keyed
- BR24_TS136 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Contactless Mobile Commerce Device
- BR24_TS137 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Magnetic Stripe
- BR24_TS138 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Contactless Magnetic Stripe
- BR24_TS139 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Manual / Keyed
- BR24_TS140 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Contactless Mobile Commerce Device
- BR24_TS141 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Magnetic Stripe
- BR24_TS142 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Contactless Magnetic Stripe
- BR24_TS143 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Manual / Keyed
- BR24_TS144 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Contactless Mobile Commerce Device
- BR24_TS145 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Magnetic Stripe
- BR24_TS146 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Contactless Magnetic Stripe
- BR24_TS147 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Manual / Keyed
- BR24_TS148 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Contactless Mobile Commerce Device
- BR24_TS149 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Magnetic Stripe
- BR24_TS150 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Contactless Magnetic Stripe
- BR24_TS151 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Manual / Keyed
- BR24_TS152 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Contactless Mobile Commerce Device
- BR24_TS153 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Inquiry – Magnetic Stripe
- BR24_TS154 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Inquiry – Contactless Magnetic Stripe
- BR24_TS155 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Inquiry – Manual / Keyed
- BR24_TS156 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Inquiry – Contactless Mobile Commerce Device
- BR24_TS157 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Activate – Magnetic Stripe
- BR24_TS158 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Activate – Contactless Magnetic Stripe
- BR24_TS159 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Activate – Manual / Keyed
- BR24_TS160 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Activate – Contactless Mobile Commerce Device
- BR24_TS161 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Deactivate – Magnetic Stripe
- BR24_TS162 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Deactivate – Contactless Magnetic Stripe
- BR24_TS163 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Deactivate – Manual / Keyed
- BR24_TS164 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Deactivate – Contactless Mobile Commerce Device
- BR24_TS165 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Merge – Magnetic Stripe
- BR24_TS166 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Merge – Contactless Magnetic Stripe
- BR24_TS167 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Merge – Manual / Keyed
- BR24_TS168 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Merge – Contactless Mobile Commerce Device
- BR24_TS169 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Replace Card – Magnetic Stripe
- BR24_TS170 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Replace Card – Contactless Magnetic Stripe
- BR24_TS171 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Replace Card – Manual / Keyed
- BR24_TS172 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Replace Card – Contactless Mobile Commerce Device
- BR24_TS173 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Recharge Card – Magnetic Stripe
- BR24_TS174 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Recharge Card – Contactless Magnetic Stripe
- BR24_TS175 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Recharge Card – Manual / Keyed
- BR24_TS176 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Recharge Card – Contactless Mobile Commerce Device
- BR24_TS177 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Magnetic Stripe
- BR24_TS178 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Contactless Magnetic Stripe
- BR24_TS179 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Manual / Keyed
- BR24_TS180 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Purchase/Capture – Contactless Mobile Commerce Device
- BR24_TS181 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Magnetic Stripe
- BR24_TS182 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Contactless Magnetic Stripe
- BR24_TS183 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Manual / Keyed
- BR24_TS184 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Authorization Only – Contactless Mobile Commerce Device
- BR24_TS185 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Magnetic Stripe
- BR24_TS186 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Contactless Magnetic Stripe
- BR24_TS187 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Manual / Keyed
- BR24_TS188 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Merchandise Return – Contactless Mobile Commerce Device
- BR24_TS189 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Inquiry – Magnetic Stripe
- BR24_TS190 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Inquiry – Contactless Magnetic Stripe
- BR24_TS191 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Inquiry – Manual / Keyed
- BR24_TS192 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Inquiry – Contactless Mobile Commerce Device
- BR24_TS193 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Activate – Magnetic Stripe
- BR24_TS194 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Activate – Contactless Magnetic Stripe
- BR24_TS195 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Activate – Manual / Keyed
- BR24_TS196 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Activate – Contactless Mobile Commerce Device
- BR24_TS197 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Deactivate – Magnetic Stripe
- BR24_TS198 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Deactivate – Contactless Magnetic Stripe
- BR24_TS199 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Deactivate – Manual / Keyed
- BR24_TS200 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Deactivate – Contactless Mobile Commerce Device
- BR24_TS201 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Merge – Magnetic Stripe
- BR24_TS202 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Merge – Contactless Magnetic Stripe
- BR24_TS203 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Merge – Manual / Keyed
- BR24_TS204 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Balance Merge – Contactless Mobile Commerce Device
- BR24_TS205 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Replace Card – Magnetic Stripe
- BR24_TS206 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Replace Card – Contactless Magnetic Stripe
- BR24_TS207 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Replace Card – Manual / Keyed
- BR24_TS208 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Replace Card – Contactless Mobile Commerce Device
- BR24_TS209 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Recharge Card – Magnetic Stripe
- BR24_TS210 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Recharge Card – Contactless Magnetic Stripe
- BR24_TS211 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Recharge Card – Manual / Keyed
- BR24_TS212 BUYPASS ATL105 ESI Loyalty (Canada) Stored Value Recharge Card – Contactless Mobile Commerce Device

## Planned but not generated

- BR24_TS1 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR24_TS1 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR24_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 108 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS2 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR24_TS2 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR24_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 107 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS3 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR24_TS3 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR24_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 108 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS4 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR24_TS4 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR24_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 108 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 62 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 69 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 68 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 69 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS9 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR24_TS9 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR24_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 121 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS10 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR24_TS10 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR24_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 123 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS11 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR24_TS11 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR24_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 123 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS12 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR24_TS12 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR24_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 123 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS13 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR24_TS13 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR24_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS14 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR24_TS14 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR24_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS15 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR24_TS15 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR24_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS16 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR24_TS16 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR24_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS17 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_ACTIVATION
- BR24_TS17 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_ACTIVATION
- BR24_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS18 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_ACTIVATION
- BR24_TS18 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_ACTIVATION
- BR24_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS19 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_ACTIVATION
- BR24_TS19 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_ACTIVATION
- BR24_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS20 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_ACTIVATION
- BR24_TS20 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_ACTIVATION
- BR24_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS21 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_DEACTIVATION
- BR24_TS21 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_DEACTIVATION
- BR24_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS22 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_DEACTIVATION
- BR24_TS22 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_DEACTIVATION
- BR24_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS23 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_DEACTIVATION
- BR24_TS23 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_DEACTIVATION
- BR24_TS23 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS23 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS24 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_DEACTIVATION
- BR24_TS24 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_DEACTIVATION
- BR24_TS24 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS24 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS25 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_BALANCE_MERGE
- BR24_TS25 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_BALANCE_MERGE
- BR24_TS25 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS25 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS26 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_BALANCE_MERGE
- BR24_TS26 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_BALANCE_MERGE
- BR24_TS26 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS26 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS27 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_BALANCE_MERGE
- BR24_TS27 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_BALANCE_MERGE
- BR24_TS27 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS27 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS28 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_BALANCE_MERGE
- BR24_TS28 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_BALANCE_MERGE
- BR24_TS28 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS28 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS29 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_REPLACE_CARD
- BR24_TS29 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_REPLACE_CARD
- BR24_TS29 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS29 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS30 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_REPLACE_CARD
- BR24_TS30 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_REPLACE_CARD
- BR24_TS30 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS30 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS31 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_REPLACE_CARD
- BR24_TS31 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_REPLACE_CARD
- BR24_TS31 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS31 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS32 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_REPLACE_CARD
- BR24_TS32 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_REPLACE_CARD
- BR24_TS32 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS32 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS33 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_RECHARGE
- BR24_TS33 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_RECHARGE
- BR24_TS33 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS33 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS34 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_RECHARGE
- BR24_TS34 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_RECHARGE
- BR24_TS34 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS34 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS35 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_RECHARGE
- BR24_TS35 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_RECHARGE
- BR24_TS35 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS35 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS36 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_RECHARGE
- BR24_TS36 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_RECHARGE
- BR24_TS36 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS36 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS37 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR24_TS37 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR24_TS37 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS37 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS38 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR24_TS38 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR24_TS38 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS38 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS39 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR24_TS39 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR24_TS39 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS39 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS40 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR24_TS40 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR24_TS40 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS40 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS41 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR24_TS41 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR24_TS41 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS41 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS42 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR24_TS42 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR24_TS42 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS42 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS43 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR24_TS43 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR24_TS43 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS43 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS44 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR24_TS44 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR24_TS44 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS44 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS45 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR24_TS45 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR24_TS45 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS45 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS46 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR24_TS46 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR24_TS46 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS46 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS47 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR24_TS47 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR24_TS47 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS47 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS48 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR24_TS48 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR24_TS48 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS48 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS49 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR24_TS49 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR24_TS49 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS49 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS50 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR24_TS50 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR24_TS50 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS50 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS51 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR24_TS51 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR24_TS51 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS51 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS52 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR24_TS52 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR24_TS52 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS52 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS53 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR24_TS53 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR24_TS53 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS53 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS54 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR24_TS54 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR24_TS54 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS54 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS55 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR24_TS55 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR24_TS55 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS55 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS56 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR24_TS56 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR24_TS56 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS56 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS129 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR24_TS129 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR24_TS129 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS129 : TEMPLATE_NOT_FOR_SCENARIO: 16 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS130 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR24_TS130 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR24_TS130 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS130 : TEMPLATE_NOT_FOR_SCENARIO: 16 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS131 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR24_TS131 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR24_TS131 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS131 : TEMPLATE_NOT_FOR_SCENARIO: 16 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS132 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR24_TS132 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR24_TS132 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS132 : TEMPLATE_NOT_FOR_SCENARIO: 16 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS133 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR24_TS133 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR24_TS133 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS133 : TEMPLATE_NOT_FOR_SCENARIO: 13 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS134 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR24_TS134 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR24_TS134 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS134 : TEMPLATE_NOT_FOR_SCENARIO: 13 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS135 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR24_TS135 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR24_TS135 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS135 : TEMPLATE_NOT_FOR_SCENARIO: 13 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS136 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR24_TS136 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR24_TS136 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS136 : TEMPLATE_NOT_FOR_SCENARIO: 13 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS137 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR24_TS137 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR24_TS137 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS137 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS138 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR24_TS138 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR24_TS138 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS138 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS139 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR24_TS139 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR24_TS139 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS139 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS140 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR24_TS140 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR24_TS140 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR24_TS140 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR24_TS57 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS58 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS59 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS60 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS61 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS62 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS63 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS64 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS65 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS66 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS67 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS68 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS69 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS70 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS71 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS72 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS73 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS74 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS75 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS76 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS77 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS78 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS79 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS80 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS81 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS82 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS83 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS84 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS85 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS86 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS87 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS88 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS89 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS90 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS91 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS92 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS93 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS94 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS95 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS96 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS97 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS98 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS99 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS100 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS101 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS102 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS103 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS104 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS105 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS106 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS107 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS108 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS109 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS110 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS111 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS112 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS113 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS114 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS115 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS116 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS117 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS118 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS119 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS120 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS121 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS122 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS123 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS124 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS125 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS126 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS127 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS128 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS141 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS142 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS143 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS144 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS145 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS146 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS147 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS148 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS149 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS150 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS151 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS152 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS153 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS154 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS155 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS156 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS157 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS158 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS159 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS160 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS161 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS162 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS163 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS164 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS165 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS166 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS167 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS168 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS169 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS170 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS171 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS172 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS173 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS174 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS175 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS176 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS177 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS178 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS179 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS180 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS181 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS182 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS183 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS184 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS185 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS186 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS187 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS188 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS189 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS190 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS191 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS192 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS193 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS194 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS195 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS196 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS197 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS198 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS199 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS200 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS201 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS202 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS203 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS204 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS205 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS206 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS207 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS208 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS209 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS210 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS211 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR24_TS212 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

12 of 12 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (32)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-RETURN-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-PURCHASE-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-RETURN-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-ESI_LOYALTY_CANADA-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |

## Validation findings

- T3_entry_lifecycle: TC-008688 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008689 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008690 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008690 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008691 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008692 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008692 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008692 step 4: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008693 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008694 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008748 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008749 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008750 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008750 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008751 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008751 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008752 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008753 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008755 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008755 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008756 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008757 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008760 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-008845 step 1: required Segment 123 not populated
- T3_entry_lifecycle: TC-008866 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
