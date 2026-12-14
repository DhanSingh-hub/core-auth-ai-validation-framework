# Test cases - BR25 BUYPASS ATL105 Everywhere Gift Card Stored Value

Build `full-atl105-168c5457e9`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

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

## BR25 BUYPASS ATL105 Everywhere Gift Card Stored Value


### BR25_TS1 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS1_TC1 | TC-008952 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR25_TS1_TC2 | TC-008953 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR25_TS1_TC3 | TC-008954 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR25_TS1_TC4 | TC-008955 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR25_TS1_TC5 | TC-008956 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR25_TS1_TC6 | TC-008957 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR25_TS1_TC7 | TC-008958 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR25_TS1_TC8 | TC-008959 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR25_TS1_TC9 | TC-008960 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR25_TS1_TC10 | TC-008961 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR25_TS2 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS2_TC1 | TC-008963 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS2_TC2 | TC-008964 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS2_TC3 | TC-008965 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS2_TC4 | TC-008966 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS2_TC5 | TC-008967 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR25_TS2_TC6 | TC-008968 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS2_TC7 | TC-008969 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR25_TS2_TC8 | TC-008970 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR25_TS2_TC9 | TC-008971 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR25_TS2_TC10 | TC-008972 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS2_TC11 | TC-008974 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS3 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS3_TC1 | TC-008975 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS3_TC2 | TC-008976 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS3_TC3 | TC-008977 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS3_TC4 | TC-008978 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS3_TC5 | TC-008979 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR25_TS3_TC6 | TC-008980 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS3_TC7 | TC-008981 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR25_TS3_TC8 | TC-008982 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR25_TS3_TC9 | TC-008983 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR25_TS3_TC10 | TC-008984 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS3_TC11 | TC-008985 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS4 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS4_TC1 | TC-008986 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS4_TC2 | TC-008987 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS4_TC3 | TC-008988 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS4_TC4 | TC-008989 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS4_TC5 | TC-008990 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR25_TS4_TC6 | TC-008991 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS4_TC7 | TC-008992 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR25_TS4_TC8 | TC-008993 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR25_TS4_TC9 | TC-008994 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR25_TS4_TC10 | TC-008995 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS4_TC11 | TC-008996 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS5 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS5_TC1 | TC-008997 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR25_TS5_TC2 | TC-008999 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR25_TS5_TC3 | TC-009000 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR25_TS5_TC4 | TC-009001 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Customer Name → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR25_TS5_TC5 | TC-009003 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR25_TS5_TC6 | TC-009004 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Cardholder Language → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR25_TS5_TC7 | TC-009008 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 3 | 1: 2 (FLAG) | pending_sme |
| BR25_TS5_TC8 | TC-009009 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with avs = true → approved (to confirm) | decision_table | 3 | 1: 3 (FLAG) | pending_sme |
| BR25_TS5_TC9 | TC-009010 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = offline_pin → approved | decision_table | 3 | 1: 2 (ASSERT) | pending_sme |
| BR25_TS5_TC10 | TC-009011 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with cvm = online_pin → approved | decision_table | 3 | 1: 2 (ASSERT) | pending_sme |
| BR25_TS5_TC11 | TC-009012 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 with the table sent) → approved | decision_table | 3 | 1: 2 (ASSERT) | pending_sme |
| BR25_TS5_TC12 | TC-009013 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only (terminal state code 00 without the table) → declined (to confirm) | decision_table | 3 | 1: 1 (FLAG) | pending_sme |
| BR25_TS5_TC13 | TC-009014 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR25_TS5_TC14 | TC-009015 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR25_TS5_TC15 | TC-009016 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR25_TS5_TC16 | TC-009017 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR25_TS5_TC17 | TC-009018 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR25_TS5_TC18 | TC-009019 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR25_TS5_TC19 | TC-009020 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) | valid_flow | 3 -> 3 | 1: F (FLAG) ; 2: 2 (FLAG) | pending_sme |
| BR25_TS5_TC20 | TC-009021 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR25_TS5_TC21 | TC-009022 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR25_TS5_TC22 | TC-009023 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR25_TS5_TC23 | TC-009024 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR25_TS5_TC24 | TC-009026 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR25_TS5_TC25 | TC-009028 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved | response_check | 3 | 1: 2 (ASSERT) | pending_sme |
| BR25_TS5_TC26 | TC-009030 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved | response_check | 3 | 1: 2 (ASSERT) | pending_sme |
| BR25_TS5_TC27 | TC-009031 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS5_TC28 | TC-009032 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS5_TC29 | TC-009033 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS6 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS6_TC1 | TC-009034 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS6_TC2 | TC-009036 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS6_TC3 | TC-009037 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS6_TC4 | TC-009038 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Customer Name → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS6_TC5 | TC-009040 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fraud Enhanced Data → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS6_TC6 | TC-009041 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Cardholder Language → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS6_TC7 | TC-009045 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with avs = true → approved (to confirm) (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS6_TC8 | TC-009046 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = offline_pin → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS6_TC9 | TC-009047 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with cvm = online_pin → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS6_TC10 | TC-009048 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS6_TC11 | TC-009049 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS6_TC12 | TC-009050 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR25_TS6_TC13 | TC-009051 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR25_TS6_TC14 | TC-009052 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS6_TC15 | TC-009053 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS6_TC16 | TC-009054 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 3 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS6_TC17 | TC-009055 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR25_TS6_TC18 | TC-009056 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR25_TS6_TC19 | TC-009057 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR25_TS6_TC20 | TC-009058 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS6_TC21 | TC-009060 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS6_TC22 | TC-009061 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS6_TC23 | TC-009062 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS6_TC24 | TC-009064 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with CVV Information (match), result returned → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS7 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS7_TC1 | TC-009065 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS7_TC2 | TC-009067 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS7_TC3 | TC-009068 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS7_TC4 | TC-009069 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Customer Name → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS7_TC5 | TC-009071 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Fraud Enhanced Data → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS7_TC6 | TC-009072 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Cardholder Language → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS7_TC7 | TC-009076 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with avs = true → approved (to confirm) (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS7_TC8 | TC-009077 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = offline_pin → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS7_TC9 | TC-009078 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with cvm = online_pin → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS7_TC10 | TC-009079 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with track = 1 → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS7_TC11 | TC-009080 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS7_TC12 | TC-009081 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS7_TC13 | TC-009082 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR25_TS7_TC14 | TC-009083 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR25_TS7_TC15 | TC-009084 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS7_TC16 | TC-009085 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS7_TC17 | TC-009086 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 3 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS7_TC18 | TC-009087 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR25_TS7_TC19 | TC-009088 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR25_TS7_TC20 | TC-009089 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR25_TS7_TC21 | TC-009090 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS7_TC22 | TC-009092 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS7_TC23 | TC-009093 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS7_TC24 | TC-009094 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS7_TC25 | TC-009096 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Authorization Only with CVV Information (match), result returned → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS8 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS8_TC1 | TC-009214 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Prompt Code one byte over its documented maximum length (4) → declined (support to confirm) | single_rule_broken | Financial Transaction Request | not stated by the spec (FLAG) | pending_sme |
| BR25_TS8_TC2 | TC-009097 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS8_TC3 | TC-009099 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS8_TC4 | TC-009100 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS8_TC5 | TC-009101 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Customer Name → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS8_TC6 | TC-009103 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fraud Enhanced Data → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS8_TC7 | TC-009104 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Cardholder Language → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS8_TC8 | TC-009108 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with avs = true → approved (to confirm) (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS8_TC9 | TC-009109 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = offline_pin → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS8_TC10 | TC-009110 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with cvm = online_pin → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS8_TC11 | TC-009111 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with NFC Payment Tokenization Data Segment sent → approved (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS8_TC12 | TC-009112 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS8_TC13 | TC-009113 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS8_TC14 | TC-009114 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR25_TS8_TC15 | TC-009115 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR25_TS8_TC16 | TC-009116 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS8_TC17 | TC-009117 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS8_TC18 | TC-009118 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 3 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS8_TC19 | TC-009119 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR25_TS8_TC20 | TC-009120 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR25_TS8_TC21 | TC-009121 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR25_TS8_TC22 | TC-009122 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS8_TC23 | TC-009124 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS8_TC24 | TC-009125 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS8_TC25 | TC-009126 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS8_TC26 | TC-009128 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with CVV Information (match), result returned → approved (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS9 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS9_TC1 | TC-009129 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR25_TS9_TC2 | TC-009130 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR25_TS9_TC3 | TC-009132 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm) | single_rule_broken | 7 -> U | 1: 0 (ASSERT) ; 2: 1 (FLAG) | pending_sme |

### BR25_TS10 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS10_TC1 | TC-009133 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS10_TC2 | TC-009134 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS10_TC3 | TC-009135 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS11 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS11_TC1 | TC-009136 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS11_TC2 | TC-009137 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS11_TC3 | TC-009138 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS12 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS12_TC1 | TC-009139 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS12_TC2 | TC-009140 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS12_TC3 | TC-009141 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS13 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Inquiry – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS13_TC1 | TC-009142 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR25_TS13_TC2 | TC-009143 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR25_TS14 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Inquiry – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS14_TC1 | TC-009145 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS14_TC2 | TC-009146 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS14_TC3 | TC-009147 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS15 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Inquiry – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS15_TC1 | TC-009148 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS15_TC2 | TC-009149 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS15_TC3 | TC-009150 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS16 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Inquiry – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS16_TC1 | TC-009151 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS16_TC2 | TC-009152 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS16_TC3 | TC-009153 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS17 BUYPASS ATL105 Everywhere Gift Card Stored Value Activate – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS17_TC1 | TC-009154 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Activate → approved | happy_path | K | 1: approved (any of 0) (INFER) | pending_sme |
| BR25_TS17_TC2 | TC-009155 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved | running_total | K -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR25_TS18 BUYPASS ATL105 Everywhere Gift Card Stored Value Activate – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS18_TC1 | TC-009157 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate → approved (support to confirm) | happy_path | K | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS18_TC2 | TC-009158 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | K -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS18_TC3 | TC-009159 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Activate (card issuer declines) → declined (to confirm) (support to confirm) | response_check | K | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS19 BUYPASS ATL105 Everywhere Gift Card Stored Value Activate – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS19_TC1 | TC-009160 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Activate → approved (support to confirm) | happy_path | K | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS19_TC2 | TC-009161 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Activate, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | K -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS19_TC3 | TC-009162 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Activate (card issuer declines) → declined (to confirm) (support to confirm) | response_check | K | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS20 BUYPASS ATL105 Everywhere Gift Card Stored Value Activate – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS20_TC1 | TC-009163 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate → approved (support to confirm) | happy_path | K | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS20_TC2 | TC-009164 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | K -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS20_TC3 | TC-009165 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Activate (card issuer declines) → declined (to confirm) (support to confirm) | response_check | K | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS21 BUYPASS ATL105 Everywhere Gift Card Stored Value Deactivate – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS21_TC1 | TC-009166 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate → approved | happy_path | L | 1: approved (any of 0) (INFER) | pending_sme |
| BR25_TS21_TC2 | TC-009167 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved | running_total | L -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR25_TS22 BUYPASS ATL105 Everywhere Gift Card Stored Value Deactivate – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS22_TC1 | TC-009169 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate → approved (support to confirm) | happy_path | L | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS22_TC2 | TC-009170 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | L -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS22_TC3 | TC-009171 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Deactivate (card issuer declines) → declined (to confirm) (support to confirm) | response_check | L | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS23 BUYPASS ATL105 Everywhere Gift Card Stored Value Deactivate – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS23_TC1 | TC-009172 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Deactivate → approved (support to confirm) | happy_path | L | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS23_TC2 | TC-009173 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | L -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS23_TC3 | TC-009174 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Deactivate (card issuer declines) → declined (to confirm) (support to confirm) | response_check | L | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS24 BUYPASS ATL105 Everywhere Gift Card Stored Value Deactivate – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS24_TC1 | TC-009175 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate → approved (support to confirm) | happy_path | L | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS24_TC2 | TC-009176 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | L -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS24_TC3 | TC-009177 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Deactivate (card issuer declines) → declined (to confirm) (support to confirm) | response_check | L | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS25 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Merge – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS25_TC1 | TC-009178 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge → approved | happy_path | M | 1: approved (any of 0) (INFER) | pending_sme |
| BR25_TS25_TC2 | TC-009179 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved | running_total | M -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR25_TS26 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Merge – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS26_TC1 | TC-009181 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge → approved (support to confirm) | happy_path | M | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS26_TC2 | TC-009182 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | M -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS26_TC3 | TC-009183 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Balance Merge (card issuer declines) → declined (support to confirm) | response_check | M | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS27 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Merge – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS27_TC1 | TC-009184 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge → approved (support to confirm) | happy_path | M | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS27_TC2 | TC-009185 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | M -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS27_TC3 | TC-009186 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Balance Merge (card issuer declines) → declined (support to confirm) | response_check | M | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS28 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Merge – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS28_TC1 | TC-009187 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge → approved (support to confirm) | happy_path | M | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS28_TC2 | TC-009188 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | M -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS28_TC3 | TC-009189 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Balance Merge (card issuer declines) → declined (support to confirm) | response_check | M | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS29 BUYPASS ATL105 Everywhere Gift Card Stored Value Replace Card – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS29_TC1 | TC-009216 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card Required field Terminal Identifier omitted → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR25_TS29_TC2 | TC-009190 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card → approved | happy_path | N | 1: approved (any of 0) (INFER) | pending_sme |
| BR25_TS29_TC3 | TC-009191 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved | running_total | N -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR25_TS30 BUYPASS ATL105 Everywhere Gift Card Stored Value Replace Card – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS30_TC1 | TC-009193 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card → approved (support to confirm) | happy_path | N | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS30_TC2 | TC-009194 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | N -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS30_TC3 | TC-009195 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Replace Card (card issuer declines) → declined (support to confirm) | response_check | N | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS31 BUYPASS ATL105 Everywhere Gift Card Stored Value Replace Card – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS31_TC1 | TC-009215 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Replace Card Account Number one byte over its documented maximum length (24) → declined (support to confirm) | single_rule_broken | Financial Transaction Request | not stated by the spec (FLAG) | pending_sme |
| BR25_TS31_TC2 | TC-009196 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Replace Card → approved (support to confirm) | happy_path | N | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS31_TC3 | TC-009197 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | N -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS31_TC4 | TC-009198 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Replace Card (card issuer declines) → declined (support to confirm) | response_check | N | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS32 BUYPASS ATL105 Everywhere Gift Card Stored Value Replace Card – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS32_TC1 | TC-009199 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card → approved (support to confirm) | happy_path | N | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS32_TC2 | TC-009200 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | N -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS32_TC3 | TC-009201 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Replace Card (card issuer declines) → declined (support to confirm) | response_check | N | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS33 BUYPASS ATL105 Everywhere Gift Card Stored Value Recharge Card – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS33_TC1 | TC-009217 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card Required field Terminal Identifier sent empty → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR25_TS33_TC2 | TC-009202 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card → approved | happy_path | Q | 1: approved (any of 0) (INFER) | pending_sme |
| BR25_TS33_TC3 | TC-009203 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved | running_total | Q -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR25_TS34 BUYPASS ATL105 Everywhere Gift Card Stored Value Recharge Card – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS34_TC1 | TC-009205 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card → approved (support to confirm) | happy_path | Q | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS34_TC2 | TC-009206 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | Q -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS34_TC3 | TC-009207 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Magnetic Stripe Recharge Card (card issuer declines) → declined (to confirm) (support to confirm) | response_check | Q | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS35 BUYPASS ATL105 Everywhere Gift Card Stored Value Recharge Card – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS35_TC1 | TC-009208 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card → approved (support to confirm) | happy_path | Q | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS35_TC2 | TC-009209 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | Q -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS35_TC3 | TC-009210 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Manual / Keyed Recharge Card (card issuer declines) → declined (to confirm) (support to confirm) | response_check | Q | 1: not stated by the spec (FLAG) | pending_sme |

### BR25_TS36 BUYPASS ATL105 Everywhere Gift Card Stored Value Recharge Card – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR25_TS36_TC1 | TC-009211 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card → approved (support to confirm) | happy_path | Q | 1: not stated by the spec (FLAG) | pending_sme |
| BR25_TS36_TC2 | TC-009212 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | Q -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR25_TS36_TC3 | TC-009213 | BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS Contactless Mobile Commerce Device Recharge Card (card issuer declines) → declined (to confirm) (support to confirm) | response_check | Q | 1: not stated by the spec (FLAG) | pending_sme |

## Scenarios without test cases

- BR25_TS37 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Magnetic Stripe
- BR25_TS38 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe
- BR25_TS39 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Manual / Keyed
- BR25_TS40 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device
- BR25_TS41 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Magnetic Stripe
- BR25_TS42 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Contactless Magnetic Stripe
- BR25_TS43 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Manual / Keyed
- BR25_TS44 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Contactless Mobile Commerce Device
- BR25_TS45 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Magnetic Stripe
- BR25_TS46 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe
- BR25_TS47 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Manual / Keyed
- BR25_TS48 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device
- BR25_TS49 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Magnetic Stripe
- BR25_TS50 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Contactless Magnetic Stripe
- BR25_TS51 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Manual / Keyed
- BR25_TS52 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Contactless Mobile Commerce Device
- BR25_TS53 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Inquiry – Magnetic Stripe
- BR25_TS54 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Inquiry – Contactless Magnetic Stripe
- BR25_TS55 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Inquiry – Manual / Keyed
- BR25_TS56 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Inquiry – Contactless Mobile Commerce Device
- BR25_TS57 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Magnetic Stripe
- BR25_TS58 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe
- BR25_TS59 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Manual / Keyed
- BR25_TS60 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device
- BR25_TS61 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Magnetic Stripe
- BR25_TS62 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Contactless Magnetic Stripe
- BR25_TS63 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Manual / Keyed
- BR25_TS64 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Contactless Mobile Commerce Device
- BR25_TS65 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Magnetic Stripe
- BR25_TS66 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Contactless Magnetic Stripe
- BR25_TS67 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Manual / Keyed
- BR25_TS68 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Contactless Mobile Commerce Device
- BR25_TS69 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Inquiry – Magnetic Stripe
- BR25_TS70 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Inquiry – Contactless Magnetic Stripe
- BR25_TS71 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Inquiry – Manual / Keyed
- BR25_TS72 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Inquiry – Contactless Mobile Commerce Device
- BR25_TS73 BUYPASS ATL105 Everywhere Gift Card Stored Value Activate – Magnetic Stripe
- BR25_TS74 BUYPASS ATL105 Everywhere Gift Card Stored Value Activate – Contactless Magnetic Stripe
- BR25_TS75 BUYPASS ATL105 Everywhere Gift Card Stored Value Activate – Manual / Keyed
- BR25_TS76 BUYPASS ATL105 Everywhere Gift Card Stored Value Activate – Contactless Mobile Commerce Device
- BR25_TS77 BUYPASS ATL105 Everywhere Gift Card Stored Value Deactivate – Magnetic Stripe
- BR25_TS78 BUYPASS ATL105 Everywhere Gift Card Stored Value Deactivate – Contactless Magnetic Stripe
- BR25_TS79 BUYPASS ATL105 Everywhere Gift Card Stored Value Deactivate – Manual / Keyed
- BR25_TS80 BUYPASS ATL105 Everywhere Gift Card Stored Value Deactivate – Contactless Mobile Commerce Device
- BR25_TS81 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Merge – Magnetic Stripe
- BR25_TS82 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Merge – Contactless Magnetic Stripe
- BR25_TS83 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Merge – Manual / Keyed
- BR25_TS84 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Merge – Contactless Mobile Commerce Device
- BR25_TS85 BUYPASS ATL105 Everywhere Gift Card Stored Value Replace Card – Magnetic Stripe
- BR25_TS86 BUYPASS ATL105 Everywhere Gift Card Stored Value Replace Card – Contactless Magnetic Stripe
- BR25_TS87 BUYPASS ATL105 Everywhere Gift Card Stored Value Replace Card – Manual / Keyed
- BR25_TS88 BUYPASS ATL105 Everywhere Gift Card Stored Value Replace Card – Contactless Mobile Commerce Device
- BR25_TS89 BUYPASS ATL105 Everywhere Gift Card Stored Value Recharge Card – Magnetic Stripe
- BR25_TS90 BUYPASS ATL105 Everywhere Gift Card Stored Value Recharge Card – Contactless Magnetic Stripe
- BR25_TS91 BUYPASS ATL105 Everywhere Gift Card Stored Value Recharge Card – Manual / Keyed
- BR25_TS92 BUYPASS ATL105 Everywhere Gift Card Stored Value Recharge Card – Contactless Mobile Commerce Device
- BR25_TS93 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Magnetic Stripe
- BR25_TS94 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe
- BR25_TS95 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Manual / Keyed
- BR25_TS96 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device
- BR25_TS97 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Magnetic Stripe
- BR25_TS98 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Contactless Magnetic Stripe
- BR25_TS99 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Manual / Keyed
- BR25_TS100 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Contactless Mobile Commerce Device
- BR25_TS101 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Magnetic Stripe
- BR25_TS102 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Contactless Magnetic Stripe
- BR25_TS103 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Manual / Keyed
- BR25_TS104 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Contactless Mobile Commerce Device
- BR25_TS105 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Inquiry – Magnetic Stripe
- BR25_TS106 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Inquiry – Contactless Magnetic Stripe
- BR25_TS107 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Inquiry – Manual / Keyed
- BR25_TS108 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Inquiry – Contactless Mobile Commerce Device
- BR25_TS109 BUYPASS ATL105 Everywhere Gift Card Stored Value Activate – Magnetic Stripe
- BR25_TS110 BUYPASS ATL105 Everywhere Gift Card Stored Value Activate – Contactless Magnetic Stripe
- BR25_TS111 BUYPASS ATL105 Everywhere Gift Card Stored Value Activate – Manual / Keyed
- BR25_TS112 BUYPASS ATL105 Everywhere Gift Card Stored Value Activate – Contactless Mobile Commerce Device
- BR25_TS113 BUYPASS ATL105 Everywhere Gift Card Stored Value Deactivate – Magnetic Stripe
- BR25_TS114 BUYPASS ATL105 Everywhere Gift Card Stored Value Deactivate – Contactless Magnetic Stripe
- BR25_TS115 BUYPASS ATL105 Everywhere Gift Card Stored Value Deactivate – Manual / Keyed
- BR25_TS116 BUYPASS ATL105 Everywhere Gift Card Stored Value Deactivate – Contactless Mobile Commerce Device
- BR25_TS117 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Merge – Magnetic Stripe
- BR25_TS118 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Merge – Contactless Magnetic Stripe
- BR25_TS119 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Merge – Manual / Keyed
- BR25_TS120 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Merge – Contactless Mobile Commerce Device
- BR25_TS121 BUYPASS ATL105 Everywhere Gift Card Stored Value Replace Card – Magnetic Stripe
- BR25_TS122 BUYPASS ATL105 Everywhere Gift Card Stored Value Replace Card – Contactless Magnetic Stripe
- BR25_TS123 BUYPASS ATL105 Everywhere Gift Card Stored Value Replace Card – Manual / Keyed
- BR25_TS124 BUYPASS ATL105 Everywhere Gift Card Stored Value Replace Card – Contactless Mobile Commerce Device
- BR25_TS125 BUYPASS ATL105 Everywhere Gift Card Stored Value Recharge Card – Magnetic Stripe
- BR25_TS126 BUYPASS ATL105 Everywhere Gift Card Stored Value Recharge Card – Contactless Magnetic Stripe
- BR25_TS127 BUYPASS ATL105 Everywhere Gift Card Stored Value Recharge Card – Manual / Keyed
- BR25_TS128 BUYPASS ATL105 Everywhere Gift Card Stored Value Recharge Card – Contactless Mobile Commerce Device
- BR25_TS129 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Magnetic Stripe
- BR25_TS130 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe
- BR25_TS131 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Manual / Keyed
- BR25_TS132 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device
- BR25_TS133 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Magnetic Stripe
- BR25_TS134 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Contactless Magnetic Stripe
- BR25_TS135 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Manual / Keyed
- BR25_TS136 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Contactless Mobile Commerce Device
- BR25_TS137 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Magnetic Stripe
- BR25_TS138 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Contactless Magnetic Stripe
- BR25_TS139 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Manual / Keyed
- BR25_TS140 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Contactless Mobile Commerce Device
- BR25_TS141 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Magnetic Stripe
- BR25_TS142 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe
- BR25_TS143 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Manual / Keyed
- BR25_TS144 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device
- BR25_TS145 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Magnetic Stripe
- BR25_TS146 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Contactless Magnetic Stripe
- BR25_TS147 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Manual / Keyed
- BR25_TS148 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Contactless Mobile Commerce Device
- BR25_TS149 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Magnetic Stripe
- BR25_TS150 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Contactless Magnetic Stripe
- BR25_TS151 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Manual / Keyed
- BR25_TS152 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Contactless Mobile Commerce Device
- BR25_TS153 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Inquiry – Magnetic Stripe
- BR25_TS154 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Inquiry – Contactless Magnetic Stripe
- BR25_TS155 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Inquiry – Manual / Keyed
- BR25_TS156 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Inquiry – Contactless Mobile Commerce Device
- BR25_TS157 BUYPASS ATL105 Everywhere Gift Card Stored Value Activate – Magnetic Stripe
- BR25_TS158 BUYPASS ATL105 Everywhere Gift Card Stored Value Activate – Contactless Magnetic Stripe
- BR25_TS159 BUYPASS ATL105 Everywhere Gift Card Stored Value Activate – Manual / Keyed
- BR25_TS160 BUYPASS ATL105 Everywhere Gift Card Stored Value Activate – Contactless Mobile Commerce Device
- BR25_TS161 BUYPASS ATL105 Everywhere Gift Card Stored Value Deactivate – Magnetic Stripe
- BR25_TS162 BUYPASS ATL105 Everywhere Gift Card Stored Value Deactivate – Contactless Magnetic Stripe
- BR25_TS163 BUYPASS ATL105 Everywhere Gift Card Stored Value Deactivate – Manual / Keyed
- BR25_TS164 BUYPASS ATL105 Everywhere Gift Card Stored Value Deactivate – Contactless Mobile Commerce Device
- BR25_TS165 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Merge – Magnetic Stripe
- BR25_TS166 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Merge – Contactless Magnetic Stripe
- BR25_TS167 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Merge – Manual / Keyed
- BR25_TS168 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Merge – Contactless Mobile Commerce Device
- BR25_TS169 BUYPASS ATL105 Everywhere Gift Card Stored Value Replace Card – Magnetic Stripe
- BR25_TS170 BUYPASS ATL105 Everywhere Gift Card Stored Value Replace Card – Contactless Magnetic Stripe
- BR25_TS171 BUYPASS ATL105 Everywhere Gift Card Stored Value Replace Card – Manual / Keyed
- BR25_TS172 BUYPASS ATL105 Everywhere Gift Card Stored Value Replace Card – Contactless Mobile Commerce Device
- BR25_TS173 BUYPASS ATL105 Everywhere Gift Card Stored Value Recharge Card – Magnetic Stripe
- BR25_TS174 BUYPASS ATL105 Everywhere Gift Card Stored Value Recharge Card – Contactless Magnetic Stripe
- BR25_TS175 BUYPASS ATL105 Everywhere Gift Card Stored Value Recharge Card – Manual / Keyed
- BR25_TS176 BUYPASS ATL105 Everywhere Gift Card Stored Value Recharge Card – Contactless Mobile Commerce Device
- BR25_TS177 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Magnetic Stripe
- BR25_TS178 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe
- BR25_TS179 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Manual / Keyed
- BR25_TS180 BUYPASS ATL105 Everywhere Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device
- BR25_TS181 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Magnetic Stripe
- BR25_TS182 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Contactless Magnetic Stripe
- BR25_TS183 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Manual / Keyed
- BR25_TS184 BUYPASS ATL105 Everywhere Gift Card Stored Value Authorization Only – Contactless Mobile Commerce Device
- BR25_TS185 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Magnetic Stripe
- BR25_TS186 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Contactless Magnetic Stripe
- BR25_TS187 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Manual / Keyed
- BR25_TS188 BUYPASS ATL105 Everywhere Gift Card Stored Value Merchandise Return – Contactless Mobile Commerce Device
- BR25_TS189 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Inquiry – Magnetic Stripe
- BR25_TS190 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Inquiry – Contactless Magnetic Stripe
- BR25_TS191 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Inquiry – Manual / Keyed
- BR25_TS192 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Inquiry – Contactless Mobile Commerce Device
- BR25_TS193 BUYPASS ATL105 Everywhere Gift Card Stored Value Activate – Magnetic Stripe
- BR25_TS194 BUYPASS ATL105 Everywhere Gift Card Stored Value Activate – Contactless Magnetic Stripe
- BR25_TS195 BUYPASS ATL105 Everywhere Gift Card Stored Value Activate – Manual / Keyed
- BR25_TS196 BUYPASS ATL105 Everywhere Gift Card Stored Value Activate – Contactless Mobile Commerce Device
- BR25_TS197 BUYPASS ATL105 Everywhere Gift Card Stored Value Deactivate – Magnetic Stripe
- BR25_TS198 BUYPASS ATL105 Everywhere Gift Card Stored Value Deactivate – Contactless Magnetic Stripe
- BR25_TS199 BUYPASS ATL105 Everywhere Gift Card Stored Value Deactivate – Manual / Keyed
- BR25_TS200 BUYPASS ATL105 Everywhere Gift Card Stored Value Deactivate – Contactless Mobile Commerce Device
- BR25_TS201 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Merge – Magnetic Stripe
- BR25_TS202 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Merge – Contactless Magnetic Stripe
- BR25_TS203 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Merge – Manual / Keyed
- BR25_TS204 BUYPASS ATL105 Everywhere Gift Card Stored Value Balance Merge – Contactless Mobile Commerce Device
- BR25_TS205 BUYPASS ATL105 Everywhere Gift Card Stored Value Replace Card – Magnetic Stripe
- BR25_TS206 BUYPASS ATL105 Everywhere Gift Card Stored Value Replace Card – Contactless Magnetic Stripe
- BR25_TS207 BUYPASS ATL105 Everywhere Gift Card Stored Value Replace Card – Manual / Keyed
- BR25_TS208 BUYPASS ATL105 Everywhere Gift Card Stored Value Replace Card – Contactless Mobile Commerce Device
- BR25_TS209 BUYPASS ATL105 Everywhere Gift Card Stored Value Recharge Card – Magnetic Stripe
- BR25_TS210 BUYPASS ATL105 Everywhere Gift Card Stored Value Recharge Card – Contactless Magnetic Stripe
- BR25_TS211 BUYPASS ATL105 Everywhere Gift Card Stored Value Recharge Card – Manual / Keyed
- BR25_TS212 BUYPASS ATL105 Everywhere Gift Card Stored Value Recharge Card – Contactless Mobile Commerce Device

## Planned but not generated

- BR25_TS1 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR25_TS1 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR25_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 108 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS2 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR25_TS2 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR25_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 107 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS3 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR25_TS3 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR25_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 108 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS4 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR25_TS4 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR25_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 108 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 62 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 69 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 68 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 69 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS9 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR25_TS9 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR25_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 121 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS10 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR25_TS10 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR25_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 123 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS11 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR25_TS11 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR25_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 123 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS12 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR25_TS12 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR25_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 123 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS13 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR25_TS13 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR25_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS14 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR25_TS14 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR25_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS15 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR25_TS15 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR25_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS16 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR25_TS16 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR25_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS17 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_ACTIVATION
- BR25_TS17 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_ACTIVATION
- BR25_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS18 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_ACTIVATION
- BR25_TS18 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_ACTIVATION
- BR25_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS19 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_ACTIVATION
- BR25_TS19 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_ACTIVATION
- BR25_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS20 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_ACTIVATION
- BR25_TS20 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_ACTIVATION
- BR25_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS21 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_DEACTIVATION
- BR25_TS21 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_DEACTIVATION
- BR25_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS22 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_DEACTIVATION
- BR25_TS22 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_DEACTIVATION
- BR25_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS23 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_DEACTIVATION
- BR25_TS23 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_DEACTIVATION
- BR25_TS23 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS23 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS24 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_DEACTIVATION
- BR25_TS24 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_DEACTIVATION
- BR25_TS24 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS24 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS25 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_BALANCE_MERGE
- BR25_TS25 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_BALANCE_MERGE
- BR25_TS25 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS25 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS26 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_BALANCE_MERGE
- BR25_TS26 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_BALANCE_MERGE
- BR25_TS26 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS26 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS27 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_BALANCE_MERGE
- BR25_TS27 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_BALANCE_MERGE
- BR25_TS27 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS27 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS28 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_BALANCE_MERGE
- BR25_TS28 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_BALANCE_MERGE
- BR25_TS28 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS28 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS29 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_REPLACE_CARD
- BR25_TS29 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_REPLACE_CARD
- BR25_TS29 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS29 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS30 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_REPLACE_CARD
- BR25_TS30 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_REPLACE_CARD
- BR25_TS30 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS30 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS31 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_REPLACE_CARD
- BR25_TS31 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_REPLACE_CARD
- BR25_TS31 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS31 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS32 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_REPLACE_CARD
- BR25_TS32 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_REPLACE_CARD
- BR25_TS32 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS32 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS33 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_RECHARGE
- BR25_TS33 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_RECHARGE
- BR25_TS33 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS33 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS34 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_RECHARGE
- BR25_TS34 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_RECHARGE
- BR25_TS34 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS34 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS35 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_RECHARGE
- BR25_TS35 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_RECHARGE
- BR25_TS35 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS35 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS36 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_RECHARGE
- BR25_TS36 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not SV_RECHARGE
- BR25_TS36 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS36 : TEMPLATE_NOT_FOR_SCENARIO: 124 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS37 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR25_TS37 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR25_TS37 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS37 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS38 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR25_TS38 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR25_TS38 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS38 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS39 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR25_TS39 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR25_TS39 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS39 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS40 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR25_TS40 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR25_TS40 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS40 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS41 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR25_TS41 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR25_TS41 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS41 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS42 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR25_TS42 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR25_TS42 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS42 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS43 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR25_TS43 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR25_TS43 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS43 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS44 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR25_TS44 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR25_TS44 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS44 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS45 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR25_TS45 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR25_TS45 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS45 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS46 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR25_TS46 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR25_TS46 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS46 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS47 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR25_TS47 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR25_TS47 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS47 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS48 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR25_TS48 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR25_TS48 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS48 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS49 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR25_TS49 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR25_TS49 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS49 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS50 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR25_TS50 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR25_TS50 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS50 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS51 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR25_TS51 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR25_TS51 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS51 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS52 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR25_TS52 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR25_TS52 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS52 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS53 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR25_TS53 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR25_TS53 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS53 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS54 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR25_TS54 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR25_TS54 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS54 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS55 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR25_TS55 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR25_TS55 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS55 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS56 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR25_TS56 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR25_TS56 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS56 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS129 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR25_TS129 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR25_TS129 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS129 : TEMPLATE_NOT_FOR_SCENARIO: 16 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS130 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR25_TS130 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR25_TS130 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS130 : TEMPLATE_NOT_FOR_SCENARIO: 16 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS131 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR25_TS131 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR25_TS131 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS131 : TEMPLATE_NOT_FOR_SCENARIO: 16 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS132 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR25_TS132 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR25_TS132 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS132 : TEMPLATE_NOT_FOR_SCENARIO: 16 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS133 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR25_TS133 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR25_TS133 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS133 : TEMPLATE_NOT_FOR_SCENARIO: 13 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS134 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR25_TS134 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR25_TS134 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS134 : TEMPLATE_NOT_FOR_SCENARIO: 13 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS135 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR25_TS135 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR25_TS135 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS135 : TEMPLATE_NOT_FOR_SCENARIO: 13 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS136 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR25_TS136 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR25_TS136 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS136 : TEMPLATE_NOT_FOR_SCENARIO: 13 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS137 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR25_TS137 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR25_TS137 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS137 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS138 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR25_TS138 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR25_TS138 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS138 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS139 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR25_TS139 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR25_TS139 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS139 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS140 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR25_TS140 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR25_TS140 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR25_TS140 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR25_TS57 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS58 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS59 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS60 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS61 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS62 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS63 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS64 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS65 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS66 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS67 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS68 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS69 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS70 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS71 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS72 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS73 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS74 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS75 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS76 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS77 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS78 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS79 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS80 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS81 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS82 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS83 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS84 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS85 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS86 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS87 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS88 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS89 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS90 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS91 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS92 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS93 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS94 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS95 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS96 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS97 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS98 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS99 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS100 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS101 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS102 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS103 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS104 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS105 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS106 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS107 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS108 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS109 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS110 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS111 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS112 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS113 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS114 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS115 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS116 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS117 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS118 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS119 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS120 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS121 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS122 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS123 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS124 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS125 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS126 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS127 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS128 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS141 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS142 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS143 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS144 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS145 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS146 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS147 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS148 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS149 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS150 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS151 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS152 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS153 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS154 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS155 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS156 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS157 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS158 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS159 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS160 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS161 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS162 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS163 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS164 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS165 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS166 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS167 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS168 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS169 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS170 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS171 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS172 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS173 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS174 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS175 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS176 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS177 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS178 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS179 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS180 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS181 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS182 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS183 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS184 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS185 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS186 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS187 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS188 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS189 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS190 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS191 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS192 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS193 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS194 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS195 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS196 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS197 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS198 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS199 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS200 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS201 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS202 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS203 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS204 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS205 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS206 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS207 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS208 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS209 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS210 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS211 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR25_TS212 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

12 of 12 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (32)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-RETURN-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-PURCHASE-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-RETURN-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-STORED_VALUE-EVERYWHERE_GIFT_CARD-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |

## Validation findings

- T3_entry_lifecycle: TC-008954 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008955 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008956 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008956 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008957 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008958 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008958 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008958 step 4: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008959 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-008960 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-009014 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-009015 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-009016 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-009016 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-009017 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-009017 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-009018 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-009019 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-009021 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-009021 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-009022 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-009023 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-009026 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-009111 step 1: required Segment 123 not populated
- T3_entry_lifecycle: TC-009132 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
