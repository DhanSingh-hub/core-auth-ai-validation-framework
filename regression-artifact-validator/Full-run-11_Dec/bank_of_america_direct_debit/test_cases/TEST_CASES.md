# Test cases - BR46 BUYPASS ATL105 Bank of America Direct Debit

Build `full-atl105-12b5aadd15`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 87 |
| Test cases | 183 |
| By status | pending_sme: 183 |
| By polarity | Positive: 162, Negative: 21 |
| Verification | PASS: 183 |
| Verification level | PASS: 167, PASS_WITH_ADVISORIES: 16 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 143, ASSERT: 26, INFER: 14 |
| Scenarios with test cases | 12 / 87 |
| Validation | 31 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 63 |
| decision_table Decision table | 16 |
| valid_flow Valid flow | 42 |
| invalid_transition Invalid state transition | 6 |
| fault_recovery Fault / recovery | 6 |
| idempotency_retry Idempotency / duplicate / retry | 3 |
| running_total Running total / state | 27 |
| response_check Response / oracle check | 17 |
| single_rule_broken Single rule broken | 3 |

## BR46 BUYPASS ATL105 Bank of America Direct Debit


### BR46_TS1 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR46_TS1_TC1 | TC-014410 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR46_TS1_TC2 | TC-014411 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR46_TS1_TC3 | TC-014412 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR46_TS1_TC4 | TC-014414 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR46_TS1_TC5 | TC-014415 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR46_TS1_TC6 | TC-014416 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR46_TS1_TC7 | TC-014417 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR46_TS1_TC8 | TC-014418 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR46_TS1_TC9 | TC-014420 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR46_TS1_TC10 | TC-014421 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR46_TS1_TC11 | TC-014428 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR46_TS1_TC12 | TC-014429 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR46_TS1_TC13 | TC-014430 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR46_TS1_TC14 | TC-014431 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR46_TS1_TC15 | TC-014432 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR46_TS1_TC16 | TC-014433 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | pending_sme |
| BR46_TS1_TC17 | TC-014434 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR46_TS1_TC18 | TC-014435 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR46_TS1_TC19 | TC-014436 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR46_TS1_TC20 | TC-014437 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR46_TS1_TC21 | TC-014438 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR46_TS1_TC22 | TC-014439 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR46_TS1_TC23 | TC-014440 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 0 -> Z -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR46_TS1_TC24 | TC-014441 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR46_TS1_TC25 | TC-014442 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR46_TS1_TC26 | TC-014443 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR46_TS1_TC27 | TC-014444 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR46_TS1_TC28 | TC-014445 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR46_TS1_TC29 | TC-014446 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR46_TS1_TC30 | TC-014449 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR46_TS1_TC31 | TC-014451 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR46_TS1_TC32 | TC-014452 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS1_TC33 | TC-014453 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS1_TC34 | TC-014454 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR46_TS2 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR46_TS2_TC1 | TC-014455 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC2 | TC-014456 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC3 | TC-014457 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC4 | TC-014459 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC5 | TC-014460 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC6 | TC-014461 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC7 | TC-014462 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC8 | TC-014463 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC9 | TC-014465 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC10 | TC-014466 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC11 | TC-014473 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC12 | TC-014474 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC13 | TC-014475 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC14 | TC-014476 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC15 | TC-014477 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC16 | TC-014478 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC17 | TC-014479 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC18 | TC-014480 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC19 | TC-014481 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC20 | TC-014482 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 0 -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC21 | TC-014483 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC22 | TC-014484 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC23 | TC-014485 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC24 | TC-014486 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC25 | TC-014487 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC26 | TC-014488 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC27 | TC-014490 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC28 | TC-014491 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS2_TC29 | TC-014493 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR46_TS3 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR46_TS3_TC1 | TC-014494 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC2 | TC-014495 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC3 | TC-014496 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC4 | TC-014498 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC5 | TC-014499 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC6 | TC-014500 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC7 | TC-014501 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC8 | TC-014502 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC9 | TC-014504 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC10 | TC-014505 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC11 | TC-014512 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC12 | TC-014513 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC13 | TC-014514 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC14 | TC-014515 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC15 | TC-014516 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC16 | TC-014517 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC17 | TC-014518 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC18 | TC-014519 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC19 | TC-014520 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC20 | TC-014521 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC21 | TC-014522 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 0 -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC22 | TC-014523 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC23 | TC-014524 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC24 | TC-014525 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC25 | TC-014526 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC26 | TC-014527 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC27 | TC-014528 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC28 | TC-014530 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC29 | TC-014531 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS3_TC30 | TC-014533 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR46_TS4 BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR46_TS4_TC1 | TC-014626 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only Account Number one byte over its documented maximum length (24) → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR46_TS4_TC2 | TC-014627 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only Required field Terminal Identifier sent empty → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR46_TS4_TC3 | TC-014534 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR46_TS4_TC4 | TC-014535 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR46_TS4_TC5 | TC-014536 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR46_TS4_TC6 | TC-014537 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR46_TS4_TC7 | TC-014538 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR46_TS4_TC8 | TC-014539 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR46_TS4_TC9 | TC-014540 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR46_TS4_TC10 | TC-014541 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR46_TS4_TC11 | TC-014542 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR46_TS4_TC12 | TC-014543 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR46_TS4_TC13 | TC-014544 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR46_TS4_TC14 | TC-014545 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR46_TS4_TC15 | TC-014546 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR46_TS4_TC16 | TC-014547 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR46_TS4_TC17 | TC-014548 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR46_TS4_TC18 | TC-014549 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR46_TS4_TC19 | TC-014550 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR46_TS5 BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR46_TS5_TC1 | TC-014552 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS5_TC2 | TC-014553 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS5_TC3 | TC-014554 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS5_TC4 | TC-014555 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS5_TC5 | TC-014556 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS5_TC6 | TC-014557 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS5_TC7 | TC-014558 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR46_TS5_TC8 | TC-014559 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR46_TS5_TC9 | TC-014560 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS5_TC10 | TC-014561 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS5_TC11 | TC-014562 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS5_TC12 | TC-014563 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 3 -> 3 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS5_TC13 | TC-014564 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR46_TS5_TC14 | TC-014565 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR46_TS5_TC15 | TC-014566 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR46_TS5_TC16 | TC-014567 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS5_TC17 | TC-014568 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS5_TC18 | TC-014569 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR46_TS6 BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR46_TS6_TC1 | TC-014624 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Required field Prompt Code sent empty → declined (support to confirm) | single_rule_broken | Financial Transaction Request | not stated by the spec (FLAG) | pending_sme |
| BR46_TS6_TC2 | TC-014570 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS6_TC3 | TC-014571 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 012] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS6_TC4 | TC-014572 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 013] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS6_TC5 | TC-014573 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS6_TC6 | TC-014574 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS6_TC7 | TC-014575 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS6_TC8 | TC-014576 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR46_TS6_TC9 | TC-014577 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR46_TS6_TC10 | TC-014578 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS6_TC11 | TC-014579 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS6_TC12 | TC-014580 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS6_TC13 | TC-014581 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 3 -> 3 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS6_TC14 | TC-014582 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR46_TS6_TC15 | TC-014583 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR46_TS6_TC16 | TC-014584 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR46_TS6_TC17 | TC-014585 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS6_TC18 | TC-014586 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS6_TC19 | TC-014587 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR46_TS7 BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR46_TS7_TC1 | TC-014588 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR46_TS7_TC2 | TC-014589 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR46_TS7_TC3 | TC-014590 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR46_TS7_TC4 | TC-014591 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR46_TS7_TC5 | TC-014592 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR46_TS7_TC6 | TC-014593 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR46_TS8 BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR46_TS8_TC1 | TC-014595 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS8_TC2 | TC-014596 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS8_TC3 | TC-014597 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS8_TC4 | TC-014598 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS8_TC5 | TC-014599 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR46_TS8_TC6 | TC-014600 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS8_TC7 | TC-014601 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR46_TS9 BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR46_TS9_TC1 | TC-014602 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS9_TC2 | TC-014603 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS9_TC3 | TC-014604 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS9_TC4 | TC-014605 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS9_TC5 | TC-014606 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR46_TS9_TC6 | TC-014607 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS9_TC7 | TC-014608 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR46_TS10 BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR46_TS10_TC1 | TC-014609 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR46_TS10_TC2 | TC-014610 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 012] | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR46_TS10_TC3 | TC-014611 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 013] | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR46_TS10_TC4 | TC-014612 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR46_TS11 BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR46_TS11_TC1 | TC-014614 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS11_TC2 | TC-014615 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 012] (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS11_TC3 | TC-014616 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 013] (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS11_TC4 | TC-014617 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS11_TC5 | TC-014618 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR46_TS12 BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR46_TS12_TC1 | TC-014619 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS12_TC2 | TC-014620 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 012] (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS12_TC3 | TC-014621 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 013] (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR46_TS12_TC4 | TC-014622 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR46_TS12_TC5 | TC-014623 | BUYPASS ATL105 Bank of America Direct Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

## Scenarios without test cases

- BR46_TS13 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe
- BR46_TS14 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe
- BR46_TS15 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR46_TS16 BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe
- BR46_TS17 BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe
- BR46_TS18 BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device
- BR46_TS19 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe
- BR46_TS20 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe
- BR46_TS21 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR46_TS22 BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Magnetic Stripe
- BR46_TS23 BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Magnetic Stripe
- BR46_TS24 BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Mobile Commerce Device
- BR46_TS25 BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Magnetic Stripe
- BR46_TS26 BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Magnetic Stripe
- BR46_TS27 BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Mobile Commerce Device
- BR46_TS28 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe
- BR46_TS29 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe
- BR46_TS30 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR46_TS31 BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe
- BR46_TS32 BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe
- BR46_TS33 BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device
- BR46_TS34 BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Magnetic Stripe
- BR46_TS35 BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Magnetic Stripe
- BR46_TS36 BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Mobile Commerce Device
- BR46_TS37 BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Magnetic Stripe
- BR46_TS38 BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Magnetic Stripe
- BR46_TS39 BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Mobile Commerce Device
- BR46_TS40 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe
- BR46_TS41 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe
- BR46_TS42 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR46_TS43 BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe
- BR46_TS44 BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe
- BR46_TS45 BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device
- BR46_TS46 BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Magnetic Stripe
- BR46_TS47 BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Magnetic Stripe
- BR46_TS48 BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Mobile Commerce Device
- BR46_TS49 BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Magnetic Stripe
- BR46_TS50 BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Magnetic Stripe
- BR46_TS51 BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Mobile Commerce Device
- BR46_TS52 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe
- BR46_TS53 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe
- BR46_TS54 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR46_TS55 BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe
- BR46_TS56 BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe
- BR46_TS57 BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device
- BR46_TS58 BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Magnetic Stripe
- BR46_TS59 BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Magnetic Stripe
- BR46_TS60 BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Mobile Commerce Device
- BR46_TS61 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe
- BR46_TS62 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe
- BR46_TS63 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR46_TS64 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe
- BR46_TS65 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe
- BR46_TS66 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR46_TS67 BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe
- BR46_TS68 BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe
- BR46_TS69 BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device
- BR46_TS70 BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Magnetic Stripe
- BR46_TS71 BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Magnetic Stripe
- BR46_TS72 BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Mobile Commerce Device
- BR46_TS73 BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Magnetic Stripe
- BR46_TS74 BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Magnetic Stripe
- BR46_TS75 BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Mobile Commerce Device
- BR46_TS76 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe
- BR46_TS77 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe
- BR46_TS78 BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR46_TS79 BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe
- BR46_TS80 BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe
- BR46_TS81 BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device
- BR46_TS82 BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Magnetic Stripe
- BR46_TS83 BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Magnetic Stripe
- BR46_TS84 BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Mobile Commerce Device
- BR46_TS85 BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Magnetic Stripe
- BR46_TS86 BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Magnetic Stripe
- BR46_TS87 BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Mobile Commerce Device

## Planned but not generated

- BR46_TS1 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR46_TS1 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR46_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 44 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS2 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR46_TS2 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR46_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 50 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS3 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR46_TS3 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR46_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 49 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 106 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 106 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 106 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS7 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR46_TS7 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR46_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 115 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS8 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR46_TS8 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR46_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 116 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS9 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR46_TS9 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR46_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 116 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS10 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR46_TS10 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR46_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 119 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS11 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR46_TS11 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR46_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 119 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS12 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR46_TS12 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR46_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 119 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS13 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR46_TS13 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR46_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS14 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR46_TS14 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR46_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS15 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR46_TS15 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR46_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS16 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR46_TS16 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR46_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS17 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR46_TS17 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR46_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS18 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR46_TS18 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR46_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS19 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR46_TS19 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR46_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS20 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR46_TS20 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR46_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS21 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR46_TS21 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR46_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS22 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR46_TS22 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR46_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS23 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR46_TS23 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR46_TS23 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS23 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS24 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR46_TS24 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR46_TS24 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS24 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS25 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR46_TS25 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR46_TS25 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS25 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS26 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR46_TS26 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR46_TS26 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS26 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS27 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR46_TS27 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR46_TS27 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS27 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS52 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR46_TS52 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR46_TS52 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS52 : TEMPLATE_NOT_FOR_SCENARIO: 6 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS53 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR46_TS53 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR46_TS53 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS53 : TEMPLATE_NOT_FOR_SCENARIO: 6 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS54 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR46_TS54 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR46_TS54 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS54 : TEMPLATE_NOT_FOR_SCENARIO: 6 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS55 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR46_TS55 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR46_TS55 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS55 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS56 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR46_TS56 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR46_TS56 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS56 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS57 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR46_TS57 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR46_TS57 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS57 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS58 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR46_TS58 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR46_TS58 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS58 : TEMPLATE_NOT_FOR_SCENARIO: 13 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS59 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR46_TS59 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR46_TS59 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS59 : TEMPLATE_NOT_FOR_SCENARIO: 13 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS60 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR46_TS60 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR46_TS60 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS60 : TEMPLATE_NOT_FOR_SCENARIO: 13 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS61 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR46_TS61 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR46_TS61 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS61 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS62 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR46_TS62 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR46_TS62 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS62 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS63 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR46_TS63 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR46_TS63 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR46_TS63 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR46_TS28 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS29 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS30 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS31 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS32 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS33 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS34 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS35 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS36 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS37 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS38 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS39 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS40 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS41 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS42 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS43 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS44 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS45 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS46 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS47 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS48 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS49 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS50 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS51 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS64 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS65 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS66 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS67 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS68 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS69 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS70 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS71 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS72 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS73 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS74 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS75 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS76 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS77 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS78 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS79 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS80 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS81 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS82 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS83 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS84 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS85 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS86 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR46_TS87 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

12 of 12 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (27)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@MCC_5542 | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542 |
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542 |
| scenario_without_test_cases | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542 |

## Validation findings

- T3_entry_lifecycle: TC-014435 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014436 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014437 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014438 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014440 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014440 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014441 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014441 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014442 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014443 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014443 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014443 step 4: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014444 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014445 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-014515 step 1: required Segment 123 not populated
- T3_entry_lifecycle: TC-014538 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014539 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014540 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014540 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014541 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014541 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014542 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014543 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014544 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014546 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014546 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014547 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014548 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014550 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014591 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-014592 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
