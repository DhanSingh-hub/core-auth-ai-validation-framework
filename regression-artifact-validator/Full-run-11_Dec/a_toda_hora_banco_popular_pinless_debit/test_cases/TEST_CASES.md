# Test cases - BR37 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit

Build `full-atl105-b2fc8c5432`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 30 |
| Test cases | 75 |
| By status | pending_sme: 75 |
| By polarity | Positive: 67, Negative: 8 |
| Verification | PASS: 75 |
| Verification level | PASS_WITH_ADVISORIES: 74, PASS: 1 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 47, ASSERT: 25, INFER: 3 |
| Scenarios with test cases | 4 / 30 |
| Validation | 10 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 25 |
| alternate_path Alternate path | 6 |
| decision_table Decision table | 9 |
| valid_flow Valid flow | 6 |
| fault_recovery Fault / recovery | 4 |
| idempotency_retry Idempotency / duplicate / retry | 2 |
| running_total Running total / state | 6 |
| pairwise Interaction (pairwise) | 2 |
| response_check Response / oracle check | 10 |
| single_rule_broken Single rule broken | 5 |

## BR37 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit


### BR37_TS1 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR37_TS1_TC1 | TC-012618 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture Required field Terminal Identifier omitted → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR37_TS1_TC2 | TC-012619 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture Required field Terminal Identifier sent empty → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR37_TS1_TC3 | TC-012544 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR37_TS1_TC4 | TC-012545 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR37_TS1_TC5 | TC-012546 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR37_TS1_TC6 | TC-012547 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR37_TS1_TC7 | TC-012548 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR37_TS1_TC8 | TC-012549 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Terminal Capability Codes → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR37_TS1_TC9 | TC-012550 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR37_TS1_TC10 | TC-012551 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR37_TS1_TC11 | TC-012552 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Clerk ID → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR37_TS1_TC12 | TC-012553 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Sub Table ID "18" → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR37_TS1_TC13 | TC-012554 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR37_TS1_TC14 | TC-012555 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR37_TS1_TC15 | TC-012556 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR37_TS1_TC16 | TC-012557 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR37_TS1_TC17 | TC-012558 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR37_TS1_TC18 | TC-012559 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR37_TS1_TC19 | TC-012560 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | pending_sme |
| BR37_TS1_TC20 | TC-012561 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR37_TS1_TC21 | TC-012562 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR37_TS1_TC22 | TC-012563 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR37_TS1_TC23 | TC-012564 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR37_TS1_TC24 | TC-012565 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR37_TS1_TC25 | TC-012566 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR37_TS1_TC26 | TC-012567 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR37_TS1_TC27 | TC-012568 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR37_TS1_TC28 | TC-012569 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture on a POS terminal with online pin → approved (to confirm) | pairwise | 0 | 1: 0 (FLAG) | pending_sme |
| BR37_TS1_TC29 | TC-012570 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (Additional Information Data Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR37_TS1_TC30 | TC-012572 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR37_TS1_TC31 | TC-012573 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 0 | 1: 4 (ASSERT) | pending_sme |
| BR37_TS1_TC32 | TC-012574 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR37_TS1_TC33 | TC-012575 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR37_TS1_TC34 | TC-012576 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR37_TS1_TC35 | TC-012577 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR37_TS1_TC36 | TC-012578 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME | happy_path | 8 | 1: not stated by the spec (FLAG) | pending_sme |
| BR37_TS1_TC37 | TC-012579 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME | happy_path | S | 1: not stated by the spec (FLAG) | pending_sme |
| BR37_TS1_TC38 | TC-012580 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR37_TS1_TC39 | TC-012581 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR37_TS2 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR37_TS2_TC1 | TC-012620 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture Terminal Identifier one byte over its documented maximum length (22) → declined (support to confirm) | single_rule_broken | Financial Transaction Request | not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC2 | TC-012582 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC3 | TC-012583 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC4 | TC-012584 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC5 | TC-012585 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC6 | TC-012586 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC7 | TC-012587 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Terminal Capability Codes → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC8 | TC-012588 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC9 | TC-012589 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC10 | TC-012590 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Clerk ID → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC11 | TC-012591 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Sub Table ID "18" → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC12 | TC-012592 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC13 | TC-012593 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC14 | TC-012594 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC15 | TC-012595 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC16 | TC-012596 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC17 | TC-012597 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC18 | TC-012598 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC19 | TC-012599 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC20 | TC-012600 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC21 | TC-012601 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC22 | TC-012602 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC23 | TC-012603 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC24 | TC-012604 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture on a POS terminal with online pin → approved (to confirm) (support to confirm) | pairwise | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC25 | TC-012605 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (Additional Information Data Segment returned) → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC26 | TC-012606 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC27 | TC-012607 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC28 | TC-012608 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR37_TS2_TC29 | TC-012609 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR37_TS3 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR37_TS3_TC1 | TC-012617 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR37_TS3_TC2 | TC-012610 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR37_TS3_TC3 | TC-012611 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR37_TS3_TC4 | TC-012613 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm) | single_rule_broken | 7 -> U | 1: 0 (ASSERT) ; 2: 1 (FLAG) | pending_sme |

### BR37_TS4 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR37_TS4_TC1 | TC-012614 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR37_TS4_TC2 | TC-012615 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR37_TS4_TC3 | TC-012616 | BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

## Scenarios without test cases

- BR37_TS5 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR37_TS6 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR37_TS7 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR37_TS8 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR37_TS9 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe
- BR37_TS10 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR37_TS11 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR37_TS12 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR37_TS13 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe
- BR37_TS14 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR37_TS15 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR37_TS16 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR37_TS17 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe
- BR37_TS18 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR37_TS19 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR37_TS20 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR37_TS21 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe
- BR37_TS22 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR37_TS23 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR37_TS24 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR37_TS25 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe
- BR37_TS26 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR37_TS27 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR37_TS28 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR37_TS29 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Magnetic Stripe
- BR37_TS30 BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit Merchandise Return – Contactless Magnetic Stripe

## Planned but not generated

- BR37_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR37_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 15 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR37_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR37_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR37_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR37_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 81 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR37_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR37_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 82 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR37_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR37_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR37_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR37_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR37_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR37_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR37_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR37_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR37_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR37_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR37_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR37_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR37_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR37_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR37_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR37_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR37_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR37_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR37_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR37_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR37_TS11 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR37_TS12 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR37_TS13 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR37_TS14 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR37_TS15 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR37_TS16 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR37_TS17 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR37_TS18 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR37_TS23 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR37_TS24 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR37_TS25 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR37_TS26 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR37_TS27 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR37_TS28 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR37_TS29 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR37_TS30 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

2 of 2 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (10)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-A_TODA_HORA_BANCO_POPULAR-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |

## Validation findings

- T3_entry_lifecycle: TC-012561 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-012562 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-012564 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-012564 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-012565 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-012566 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-012566 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-012566 step 4: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-012567 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-012613 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
