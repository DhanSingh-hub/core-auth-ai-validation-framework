# Test cases - BR20 BUYPASS ATL105 Accel PINless POS Debit

Build `full-atl105-e5df6e578f`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 75 |
| Test cases | 179 |
| By status | pending_sme: 179 |
| By polarity | Positive: 165, Negative: 14 |
| Verification | PASS: 179 |
| Verification level | PASS_WITH_ADVISORIES: 178, PASS: 1 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 98, ASSERT: 72, INFER: 9 |
| Scenarios with test cases | 10 / 75 |
| Validation | 10 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 52 |
| alternate_path Alternate path | 15 |
| decision_table Decision table | 21 |
| valid_flow Valid flow | 15 |
| fault_recovery Fault / recovery | 10 |
| idempotency_retry Idempotency / duplicate / retry | 5 |
| running_total Running total / state | 15 |
| pairwise Interaction (pairwise) | 7 |
| response_check Response / oracle check | 24 |
| issuer_outcome Issuer outcome | 7 |
| single_rule_broken Single rule broken | 8 |

## BR20 BUYPASS ATL105 Accel PINless POS Debit


### BR20_TS1 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR20_TS1_TC1 | TC-007767 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Terminal Identifier one byte over its documented maximum length (22) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR20_TS1_TC2 | TC-007770 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Approval Number contains a character outside its character type (AN) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR20_TS1_TC3 | TC-007769 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined | single_rule_broken | EMV Financial Transaction Request | 1 (FLAG) | pending_sme |
| BR20_TS1_TC4 | TC-007587 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR20_TS1_TC5 | TC-007588 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS1_TC6 | TC-007589 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS1_TC7 | TC-007590 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS1_TC8 | TC-007591 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS1_TC9 | TC-007592 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS1_TC10 | TC-007593 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS1_TC11 | TC-007594 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS1_TC12 | TC-007595 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS1_TC13 | TC-007596 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS1_TC14 | TC-007597 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS1_TC15 | TC-007598 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR20_TS1_TC16 | TC-007599 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS1_TC17 | TC-007600 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS1_TC18 | TC-007601 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides | decision_table | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR20_TS1_TC19 | TC-007602 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS1_TC20 | TC-007603 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR20_TS1_TC21 | TC-007604 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR20_TS1_TC22 | TC-007605 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR20_TS1_TC23 | TC-007606 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR20_TS1_TC24 | TC-007607 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR20_TS1_TC25 | TC-007608 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR20_TS1_TC26 | TC-007609 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR20_TS1_TC27 | TC-007610 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR20_TS1_TC28 | TC-007611 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with online pin → approved (to confirm) | pairwise | 0 | 1: 0 (FLAG) | pending_sme |
| BR20_TS1_TC29 | TC-007612 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS1_TC30 | TC-007614 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS1_TC31 | TC-007615 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 0 | 1: 4 (ASSERT) | pending_sme |
| BR20_TS1_TC32 | TC-007616 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR20_TS2 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR20_TS2_TC1 | TC-007771 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Local Date and Local Time one byte over its documented maximum length (10) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR20_TS2_TC2 | TC-007766 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field Terminal Identifier sent empty → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR20_TS2_TC3 | TC-007617 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR20_TS2_TC4 | TC-007618 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS2_TC5 | TC-007619 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS2_TC6 | TC-007620 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS2_TC7 | TC-007621 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS2_TC8 | TC-007622 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS2_TC9 | TC-007623 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS2_TC10 | TC-007624 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS2_TC11 | TC-007625 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS2_TC12 | TC-007626 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS2_TC13 | TC-007627 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS2_TC14 | TC-007628 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR20_TS2_TC15 | TC-007629 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS2_TC16 | TC-007630 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS2_TC17 | TC-007631 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS2_TC18 | TC-007632 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR20_TS2_TC19 | TC-007633 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR20_TS2_TC20 | TC-007634 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR20_TS2_TC21 | TC-007635 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR20_TS2_TC22 | TC-007636 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR20_TS2_TC23 | TC-007637 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR20_TS2_TC24 | TC-007638 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR20_TS2_TC25 | TC-007639 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR20_TS2_TC26 | TC-007640 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture on a POS terminal with online pin → approved (to confirm) | pairwise | 0 | 1: 0 (FLAG) | pending_sme |
| BR20_TS2_TC27 | TC-007641 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS2_TC28 | TC-007643 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS2_TC29 | TC-007644 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 0 | 1: 4 (ASSERT) | pending_sme |
| BR20_TS2_TC30 | TC-007645 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR20_TS3 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR20_TS3_TC1 | TC-007646 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR20_TS3_TC2 | TC-007647 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS3_TC3 | TC-007648 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS3_TC4 | TC-007649 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS3_TC5 | TC-007650 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS3_TC6 | TC-007651 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Terminal Capability Codes → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS3_TC7 | TC-007652 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS3_TC8 | TC-007653 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS3_TC9 | TC-007654 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Clerk ID → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS3_TC10 | TC-007655 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Sub Table ID "18" → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS3_TC11 | TC-007656 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS3_TC12 | TC-007657 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR20_TS3_TC13 | TC-007658 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR20_TS3_TC14 | TC-007659 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS3_TC15 | TC-007660 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS3_TC16 | TC-007661 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS3_TC17 | TC-007662 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | pending_sme |
| BR20_TS3_TC18 | TC-007663 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR20_TS3_TC19 | TC-007664 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR20_TS3_TC20 | TC-007665 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR20_TS3_TC21 | TC-007666 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR20_TS3_TC22 | TC-007667 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR20_TS3_TC23 | TC-007668 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR20_TS3_TC24 | TC-007669 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR20_TS3_TC25 | TC-007670 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR20_TS3_TC26 | TC-007671 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture on a POS terminal with online pin → approved (to confirm) | pairwise | 0 | 1: 0 (FLAG) | pending_sme |
| BR20_TS3_TC27 | TC-007672 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (Additional Information Data Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS3_TC28 | TC-007674 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS3_TC29 | TC-007675 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 0 | 1: 4 (ASSERT) | pending_sme |
| BR20_TS3_TC30 | TC-007676 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR20_TS3_TC31 | TC-007677 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true, issuer returns A (Address matches, but ZIP code does not match) → issuer_decides | issuer_outcome | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR20_TS3_TC32 | TC-007678 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true, issuer returns N (Neither the address or the ZIP code match) → issuer_decides | issuer_outcome | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR20_TS3_TC33 | TC-007679 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true, issuer returns S (AVS not supported) → issuer_decides | issuer_outcome | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR20_TS3_TC34 | TC-007680 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true, issuer returns W (9-digit ZIP code matches, but address does not match) → issuer_decides | issuer_outcome | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR20_TS3_TC35 | TC-007681 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true, issuer returns X (Address and 9-digit ZIP code match) → issuer_decides | issuer_outcome | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR20_TS3_TC36 | TC-007682 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true, issuer returns Y (Address and 5-digit ZIP code match) → issuer_decides | issuer_outcome | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR20_TS3_TC37 | TC-007683 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true, issuer returns Z (5-digit ZIP code matches, but address does not match) → issuer_decides | issuer_outcome | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR20_TS3_TC38 | TC-007684 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS3_TC39 | TC-007685 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS3_TC40 | TC-007686 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS3_TC41 | TC-007687 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME | happy_path | 8 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS3_TC42 | TC-007688 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME | happy_path | S | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS3_TC43 | TC-007689 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS3_TC44 | TC-007690 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR20_TS4 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR20_TS4_TC1 | TC-007691 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC2 | TC-007692 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC3 | TC-007693 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC4 | TC-007694 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC5 | TC-007695 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC6 | TC-007696 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Terminal Capability Codes → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC7 | TC-007697 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC8 | TC-007698 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC9 | TC-007699 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Clerk ID → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC10 | TC-007700 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Sub Table ID "18" → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC11 | TC-007701 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC12 | TC-007702 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC13 | TC-007703 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC14 | TC-007704 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC15 | TC-007705 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC16 | TC-007706 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC17 | TC-007707 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC18 | TC-007708 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC19 | TC-007709 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC20 | TC-007710 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC21 | TC-007711 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC22 | TC-007712 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC23 | TC-007713 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture on a POS terminal with online pin → approved (to confirm) (support to confirm) | pairwise | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC24 | TC-007714 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (Additional Information Data Segment returned) → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC25 | TC-007715 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC26 | TC-007716 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC27 | TC-007717 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS4_TC28 | TC-007718 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR20_TS5 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR20_TS5_TC1 | TC-007719 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC2 | TC-007720 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Point-of-Service Entry Mode Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC3 | TC-007721 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC4 | TC-007722 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC5 | TC-007723 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC6 | TC-007724 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Point-of-Service Terminal Capability Codes → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC7 | TC-007725 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC8 | TC-007726 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC9 | TC-007727 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture via the alternate path for Clerk ID → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC10 | TC-007728 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture via the alternate path for Sub Table ID "18" → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC11 | TC-007729 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC12 | TC-007730 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC13 | TC-007731 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC14 | TC-007732 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC15 | TC-007733 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC16 | TC-007734 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC17 | TC-007735 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC18 | TC-007736 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC19 | TC-007737 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC20 | TC-007738 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC21 | TC-007739 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC22 | TC-007740 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC23 | TC-007741 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture on a POS terminal with online pin → approved (to confirm) (support to confirm) | pairwise | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC24 | TC-007742 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (Additional Information Data Segment returned) → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC25 | TC-007743 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC26 | TC-007744 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC27 | TC-007745 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS5_TC28 | TC-007746 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR20_TS6 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contact Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR20_TS6_TC1 | TC-007747 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR20_TS6_TC2 | TC-007748 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR20_TS6_TC3 | TC-007749 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm) | pairwise | 7 | 1: 0 (FLAG) | pending_sme |

### BR20_TS7 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR20_TS7_TC1 | TC-007768 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Terminal Identifier omitted → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR20_TS7_TC2 | TC-007765 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR20_TS7_TC3 | TC-007751 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR20_TS7_TC4 | TC-007752 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR20_TS7_TC5 | TC-007753 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm) | pairwise | 7 | 1: 0 (FLAG) | pending_sme |

### BR20_TS8 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR20_TS8_TC1 | TC-007755 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR20_TS8_TC2 | TC-007756 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR20_TS8_TC3 | TC-007758 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm) | single_rule_broken | 7 -> U | 1: 0 (ASSERT) ; 2: 1 (FLAG) | pending_sme |

### BR20_TS9 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR20_TS9_TC1 | TC-007759 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS9_TC2 | TC-007760 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR20_TS9_TC3 | TC-007761 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR20_TS10 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR20_TS10_TC1 | TC-007762 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR20_TS10_TC2 | TC-007763 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR20_TS10_TC3 | TC-007764 | BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

## Scenarios without test cases

- BR20_TS11 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip
- BR20_TS12 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip
- BR20_TS13 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR20_TS14 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR20_TS15 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback
- BR20_TS16 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip
- BR20_TS17 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip
- BR20_TS18 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR20_TS19 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR20_TS20 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback
- BR20_TS21 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contact Chip
- BR20_TS22 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip
- BR20_TS23 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe
- BR20_TS24 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR20_TS25 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback
- BR20_TS26 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip
- BR20_TS27 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip
- BR20_TS28 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR20_TS29 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR20_TS30 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback
- BR20_TS31 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contact Chip
- BR20_TS32 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip
- BR20_TS33 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe
- BR20_TS34 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR20_TS35 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback
- BR20_TS36 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip
- BR20_TS37 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip
- BR20_TS38 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR20_TS39 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR20_TS40 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback
- BR20_TS41 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contact Chip
- BR20_TS42 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip
- BR20_TS43 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe
- BR20_TS44 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR20_TS45 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback
- BR20_TS46 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip
- BR20_TS47 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip
- BR20_TS48 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR20_TS49 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR20_TS50 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback
- BR20_TS51 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contact Chip
- BR20_TS52 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip
- BR20_TS53 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe
- BR20_TS54 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR20_TS55 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback
- BR20_TS56 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip
- BR20_TS57 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip
- BR20_TS58 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR20_TS59 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR20_TS60 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback
- BR20_TS61 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contact Chip
- BR20_TS62 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip
- BR20_TS63 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe
- BR20_TS64 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR20_TS65 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback
- BR20_TS66 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contact Chip
- BR20_TS67 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – EMV Contactless Chip
- BR20_TS68 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR20_TS69 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR20_TS70 BUYPASS ATL105 Accel PINless POS Debit Purchase/Capture – Chip Fallback
- BR20_TS71 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contact Chip
- BR20_TS72 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – EMV Contactless Chip
- BR20_TS73 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Magnetic Stripe
- BR20_TS74 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR20_TS75 BUYPASS ATL105 Accel PINless POS Debit Merchandise Return – Chip Fallback

## Planned but not generated

- BR20_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 31 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 32 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 16 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 35 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 35 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 90 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 90 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 90 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 91 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 91 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS23 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS23 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS24 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS24 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS25 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS25 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS46 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS46 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS47 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS47 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS48 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS48 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS49 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS49 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS50 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS50 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS51 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS51 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS52 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS52 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS53 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS53 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS54 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS54 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS55 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR20_TS55 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR20_TS26 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS27 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS28 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS29 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS30 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS31 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS32 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS33 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS34 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS35 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS36 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS37 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS38 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS39 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS40 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS41 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS42 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS43 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS44 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS45 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS56 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS57 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS58 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS59 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS60 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS61 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS62 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS63 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS64 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS65 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS66 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS67 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS68 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS69 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS70 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS71 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS72 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS73 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS74 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR20_TS75 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

5 of 5 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (25)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-ACCEL-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |

## Validation findings

- T3_entry_lifecycle: TC-007663 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007664 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007666 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007666 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007667 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007668 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007668 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007668 step 4: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007669 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007758 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
