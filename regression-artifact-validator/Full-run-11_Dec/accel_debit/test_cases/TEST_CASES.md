# Test cases - BR19 BUYPASS ATL105 Accel Debit

Build `full-atl105-9304526272`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 175 |
| Test cases | 401 |
| By status | pending_sme: 401 |
| By polarity | Positive: 356, Negative: 45 |
| Verification | PASS: 401 |
| Verification level | PASS: 367, PASS_WITH_ADVISORIES: 34 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 256, ASSERT: 98, INFER: 47 |
| Scenarios with test cases | 25 / 175 |
| Validation | 31 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 133 |
| decision_table Decision table | 33 |
| valid_flow Valid flow | 93 |
| invalid_transition Invalid state transition | 13 |
| fault_recovery Fault / recovery | 14 |
| idempotency_retry Idempotency / duplicate / retry | 7 |
| running_total Running total / state | 57 |
| response_check Response / oracle check | 32 |
| issuer_outcome Issuer outcome | 1 |
| pairwise Interaction (pairwise) | 6 |
| single_rule_broken Single rule broken | 12 |

## BR19 BUYPASS ATL105 Accel Debit


### BR19_TS1 BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR19_TS1_TC1 | TC-007583 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined | single_rule_broken | EMV Financial Transaction Request | 1 (FLAG) | pending_sme |
| BR19_TS1_TC2 | TC-007095 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR19_TS1_TC3 | TC-007096 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) [Card Type 012] | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR19_TS1_TC4 | TC-007097 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) [Card Type 013] | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR19_TS1_TC5 | TC-007099 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS1_TC6 | TC-007100 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS1_TC7 | TC-007101 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Market-Specific Data Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS1_TC8 | TC-007102 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS1_TC9 | TC-007103 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS1_TC10 | TC-007105 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS1_TC11 | TC-007106 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS1_TC12 | TC-007113 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR19_TS1_TC13 | TC-007114 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR19_TS1_TC14 | TC-007115 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS1_TC15 | TC-007116 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS1_TC16 | TC-007117 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides | decision_table | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR19_TS1_TC17 | TC-007119 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS1_TC18 | TC-007120 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | pending_sme |
| BR19_TS1_TC19 | TC-007121 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS1_TC20 | TC-007122 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR19_TS1_TC21 | TC-007123 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR19_TS1_TC22 | TC-007124 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR19_TS1_TC23 | TC-007125 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR19_TS1_TC24 | TC-007126 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR19_TS1_TC25 | TC-007127 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 0 -> Z -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS1_TC26 | TC-007128 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR19_TS1_TC27 | TC-007129 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR19_TS1_TC28 | TC-007130 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR19_TS1_TC29 | TC-007131 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS1_TC30 | TC-007132 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS1_TC31 | TC-007133 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS1_TC32 | TC-007136 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS1_TC33 | TC-007138 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS1_TC34 | TC-007139 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending avs = true, issuer returns A (Address matches, but ZIP code does not match) → issuer_decides | issuer_outcome | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR19_TS1_TC35 | TC-007146 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS1_TC36 | TC-007147 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS1_TC37 | TC-007148 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR19_TS2 BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR19_TS2_TC1 | TC-007149 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR19_TS2_TC2 | TC-007150 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) [Card Type 012] | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR19_TS2_TC3 | TC-007151 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) [Card Type 013] | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR19_TS2_TC4 | TC-007153 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS2_TC5 | TC-007154 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS2_TC6 | TC-007155 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Market-Specific Data Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS2_TC7 | TC-007156 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS2_TC8 | TC-007157 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS2_TC9 | TC-007159 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS2_TC10 | TC-007160 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS2_TC11 | TC-007167 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR19_TS2_TC12 | TC-007168 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS2_TC13 | TC-007169 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS2_TC14 | TC-007171 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS2_TC15 | TC-007172 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR19_TS2_TC16 | TC-007173 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR19_TS2_TC17 | TC-007174 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR19_TS2_TC18 | TC-007175 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR19_TS2_TC19 | TC-007176 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR19_TS2_TC20 | TC-007177 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 0 -> Z -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS2_TC21 | TC-007178 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR19_TS2_TC22 | TC-007179 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR19_TS2_TC23 | TC-007180 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR19_TS2_TC24 | TC-007181 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS2_TC25 | TC-007182 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS2_TC26 | TC-007183 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS2_TC27 | TC-007186 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS2_TC28 | TC-007188 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR19_TS3 BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR19_TS3_TC1 | TC-007189 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR19_TS3_TC2 | TC-007190 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR19_TS3_TC3 | TC-007191 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR19_TS3_TC4 | TC-007193 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS3_TC5 | TC-007194 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS3_TC6 | TC-007195 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS3_TC7 | TC-007196 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS3_TC8 | TC-007197 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS3_TC9 | TC-007199 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS3_TC10 | TC-007200 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS3_TC11 | TC-007207 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR19_TS3_TC12 | TC-007208 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS3_TC13 | TC-007209 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS3_TC14 | TC-007210 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS3_TC15 | TC-007211 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR19_TS3_TC16 | TC-007212 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR19_TS3_TC17 | TC-007213 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR19_TS3_TC18 | TC-007214 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR19_TS3_TC19 | TC-007215 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR19_TS3_TC20 | TC-007216 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 0 -> Z -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS3_TC21 | TC-007217 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR19_TS3_TC22 | TC-007218 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR19_TS3_TC23 | TC-007219 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR19_TS3_TC24 | TC-007220 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS3_TC25 | TC-007221 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS3_TC26 | TC-007222 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS3_TC27 | TC-007225 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS3_TC28 | TC-007227 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR19_TS4 BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR19_TS4_TC1 | TC-007228 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC2 | TC-007229 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC3 | TC-007230 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC4 | TC-007232 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC5 | TC-007233 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC6 | TC-007234 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC7 | TC-007235 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC8 | TC-007236 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC9 | TC-007238 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC10 | TC-007239 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC11 | TC-007246 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC12 | TC-007247 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC13 | TC-007248 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC14 | TC-007249 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC15 | TC-007250 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC16 | TC-007251 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC17 | TC-007252 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC18 | TC-007253 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC19 | TC-007254 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC20 | TC-007255 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 0 -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC21 | TC-007256 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC22 | TC-007257 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC23 | TC-007258 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC24 | TC-007259 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC25 | TC-007260 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC26 | TC-007261 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC27 | TC-007263 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC28 | TC-007264 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS4_TC29 | TC-007266 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR19_TS5 BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR19_TS5_TC1 | TC-007267 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC2 | TC-007268 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC3 | TC-007269 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC4 | TC-007271 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC5 | TC-007272 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC6 | TC-007273 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC7 | TC-007274 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC8 | TC-007275 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC9 | TC-007277 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC10 | TC-007278 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC11 | TC-007285 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC12 | TC-007286 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC13 | TC-007287 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC14 | TC-007288 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC15 | TC-007289 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC16 | TC-007290 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC17 | TC-007291 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC18 | TC-007292 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC19 | TC-007293 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC20 | TC-007294 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 0 -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC21 | TC-007295 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC22 | TC-007296 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC23 | TC-007297 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC24 | TC-007298 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC25 | TC-007299 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC26 | TC-007300 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC27 | TC-007302 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC28 | TC-007303 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS5_TC29 | TC-007305 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR19_TS6 BUYPASS ATL105 Accel Debit Purchase/Capture – Credential on File (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR19_TS6_TC1 | TC-007306 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR19_TS6_TC2 | TC-007307 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved (to confirm) [Card Type 012] | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR19_TS6_TC3 | TC-007308 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved (to confirm) [Card Type 013] | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR19_TS6_TC4 | TC-007310 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS6_TC5 | TC-007311 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS6_TC6 | TC-007312 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with Market-Specific Data Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS6_TC7 | TC-007313 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS6_TC8 | TC-007314 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS6_TC9 | TC-007316 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS6_TC10 | TC-007317 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS6_TC11 | TC-007324 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR19_TS6_TC12 | TC-007325 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS6_TC13 | TC-007326 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS6_TC14 | TC-007327 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS6_TC15 | TC-007328 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR19_TS6_TC16 | TC-007329 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR19_TS6_TC17 | TC-007330 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR19_TS6_TC18 | TC-007331 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR19_TS6_TC19 | TC-007332 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR19_TS6_TC20 | TC-007333 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 0 -> Z -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS6_TC21 | TC-007334 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR19_TS6_TC22 | TC-007335 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR19_TS6_TC23 | TC-007336 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR19_TS6_TC24 | TC-007337 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS6_TC25 | TC-007338 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS6_TC26 | TC-007339 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS6_TC27 | TC-007342 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR19_TS6_TC28 | TC-007344 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR19_TS7 BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR19_TS7_TC1 | TC-007345 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC2 | TC-007346 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC3 | TC-007347 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC4 | TC-007349 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC5 | TC-007350 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC6 | TC-007351 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC7 | TC-007352 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC8 | TC-007353 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC9 | TC-007355 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC10 | TC-007356 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC11 | TC-007363 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC12 | TC-007364 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC13 | TC-007365 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC14 | TC-007366 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC15 | TC-007367 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC16 | TC-007368 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC17 | TC-007369 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC18 | TC-007370 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC19 | TC-007371 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC20 | TC-007372 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC21 | TC-007373 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 0 -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC22 | TC-007374 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC23 | TC-007375 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC24 | TC-007376 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC25 | TC-007377 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC26 | TC-007378 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC27 | TC-007379 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC28 | TC-007381 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC29 | TC-007382 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS7_TC30 | TC-007384 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR19_TS8 BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR19_TS8_TC1 | TC-007586 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only EMV Chip Data one byte over its documented maximum length → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR19_TS8_TC2 | TC-007385 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR19_TS8_TC3 | TC-007386 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) [Card Type 012] | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR19_TS8_TC4 | TC-007387 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) [Card Type 013] | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR19_TS8_TC5 | TC-007388 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR19_TS8_TC6 | TC-007389 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR19_TS8_TC7 | TC-007390 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR19_TS8_TC8 | TC-007391 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR19_TS8_TC9 | TC-007392 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR19_TS8_TC10 | TC-007393 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR19_TS8_TC11 | TC-007394 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR19_TS8_TC12 | TC-007395 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR19_TS8_TC13 | TC-007396 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR19_TS8_TC14 | TC-007397 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR19_TS8_TC15 | TC-007398 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR19_TS8_TC16 | TC-007399 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR19_TS8_TC17 | TC-007400 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS8_TC18 | TC-007401 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS8_TC19 | TC-007402 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS8_TC20 | TC-007403 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved | pairwise | 3 | 1: 2 (ASSERT) | pending_sme |
| BR19_TS8_TC21 | TC-007404 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR19_TS8_TC22 | TC-007406 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only sent with entry mode 10 (Credential on File, not supported) → declined (to confirm) | single_rule_broken | 3 | 1: 1 (FLAG) | pending_sme |

### BR19_TS9 BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR19_TS9_TC1 | TC-007584 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only Approval Number one byte over its documented maximum length (6) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR19_TS9_TC2 | TC-007578 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only Required field Prompt Code sent empty → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR19_TS9_TC3 | TC-007407 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR19_TS9_TC4 | TC-007408 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) [Card Type 012] | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR19_TS9_TC5 | TC-007409 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) [Card Type 013] | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR19_TS9_TC6 | TC-007410 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR19_TS9_TC7 | TC-007411 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR19_TS9_TC8 | TC-007412 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR19_TS9_TC9 | TC-007413 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR19_TS9_TC10 | TC-007414 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR19_TS9_TC11 | TC-007415 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR19_TS9_TC12 | TC-007416 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR19_TS9_TC13 | TC-007417 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR19_TS9_TC14 | TC-007418 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR19_TS9_TC15 | TC-007419 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR19_TS9_TC16 | TC-007420 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR19_TS9_TC17 | TC-007421 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR19_TS9_TC18 | TC-007422 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS9_TC19 | TC-007423 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS9_TC20 | TC-007424 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS9_TC21 | TC-007425 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved | pairwise | 3 | 1: 2 (ASSERT) | pending_sme |
| BR19_TS9_TC22 | TC-007426 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR19_TS10 BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR19_TS10_TC1 | TC-007428 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR19_TS10_TC2 | TC-007429 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR19_TS10_TC3 | TC-007430 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR19_TS10_TC4 | TC-007431 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR19_TS10_TC5 | TC-007432 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR19_TS10_TC6 | TC-007433 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR19_TS10_TC7 | TC-007434 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR19_TS10_TC8 | TC-007435 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR19_TS10_TC9 | TC-007436 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR19_TS10_TC10 | TC-007437 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR19_TS10_TC11 | TC-007438 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR19_TS10_TC12 | TC-007439 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR19_TS10_TC13 | TC-007440 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR19_TS10_TC14 | TC-007441 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS10_TC15 | TC-007442 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS10_TC16 | TC-007443 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS10_TC17 | TC-007444 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR19_TS11 BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR19_TS11_TC1 | TC-007446 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS11_TC2 | TC-007447 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS11_TC3 | TC-007448 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS11_TC4 | TC-007449 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS11_TC5 | TC-007450 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS11_TC6 | TC-007451 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS11_TC7 | TC-007452 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS11_TC8 | TC-007453 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS11_TC9 | TC-007454 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS11_TC10 | TC-007455 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS11_TC11 | TC-007456 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS11_TC12 | TC-007457 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 3 -> 3 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS11_TC13 | TC-007458 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS11_TC14 | TC-007459 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS11_TC15 | TC-007460 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS11_TC16 | TC-007461 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS11_TC17 | TC-007462 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS11_TC18 | TC-007463 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR19_TS12 BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR19_TS12_TC1 | TC-007464 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS12_TC2 | TC-007465 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) [Card Type 012] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS12_TC3 | TC-007466 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) [Card Type 013] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS12_TC4 | TC-007467 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS12_TC5 | TC-007468 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS12_TC6 | TC-007469 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS12_TC7 | TC-007470 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS12_TC8 | TC-007471 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS12_TC9 | TC-007472 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS12_TC10 | TC-007473 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS12_TC11 | TC-007474 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS12_TC12 | TC-007475 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 3 -> 3 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS12_TC13 | TC-007476 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS12_TC14 | TC-007477 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS12_TC15 | TC-007478 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS12_TC16 | TC-007479 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS12_TC17 | TC-007480 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS12_TC18 | TC-007481 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR19_TS13 BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR19_TS13_TC1 | TC-007482 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS13_TC2 | TC-007483 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 012] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS13_TC3 | TC-007484 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 013] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS13_TC4 | TC-007485 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS13_TC5 | TC-007486 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS13_TC6 | TC-007487 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS13_TC7 | TC-007488 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS13_TC8 | TC-007489 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS13_TC9 | TC-007490 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS13_TC10 | TC-007491 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS13_TC11 | TC-007492 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS13_TC12 | TC-007493 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 3 -> 3 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS13_TC13 | TC-007494 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS13_TC14 | TC-007495 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS13_TC15 | TC-007496 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS13_TC16 | TC-007497 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS13_TC17 | TC-007498 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS13_TC18 | TC-007499 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR19_TS14 BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR19_TS14_TC1 | TC-007580 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return EMV Card Sequence Number value not in its documented valid values → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR19_TS14_TC2 | TC-007500 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR19_TS14_TC3 | TC-007501 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) [Card Type 012] | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR19_TS14_TC4 | TC-007502 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) [Card Type 013] | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR19_TS14_TC5 | TC-007503 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR19_TS14_TC6 | TC-007504 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS14_TC7 | TC-007505 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS14_TC8 | TC-007506 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm) | pairwise | 7 | 1: 0 (FLAG) | pending_sme |
| BR19_TS14_TC9 | TC-007508 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return sent with entry mode 10 (Credential on File, not supported) → declined (to confirm) | single_rule_broken | 7 | 1: 1 (FLAG) | pending_sme |

### BR19_TS15 BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR19_TS15_TC1 | TC-007581 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return EMV Card Sequence Number one byte over its documented maximum length (3) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR19_TS15_TC2 | TC-007509 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR19_TS15_TC3 | TC-007510 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) [Card Type 012] | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR19_TS15_TC4 | TC-007511 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) [Card Type 013] | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR19_TS15_TC5 | TC-007512 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR19_TS15_TC6 | TC-007513 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS15_TC7 | TC-007514 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS15_TC8 | TC-007515 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm) | pairwise | 7 | 1: 0 (FLAG) | pending_sme |

### BR19_TS16 BUYPASS ATL105 Accel Debit Merchandise Return – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR19_TS16_TC1 | TC-007517 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR19_TS16_TC2 | TC-007518 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR19_TS16_TC3 | TC-007519 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR19_TS16_TC4 | TC-007520 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR19_TS16_TC5 | TC-007521 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS16_TC6 | TC-007522 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR19_TS17 BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR19_TS17_TC1 | TC-007524 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS17_TC2 | TC-007525 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS17_TC3 | TC-007526 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS17_TC4 | TC-007527 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS17_TC5 | TC-007528 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS17_TC6 | TC-007529 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS17_TC7 | TC-007530 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR19_TS18 BUYPASS ATL105 Accel Debit Merchandise Return – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR19_TS18_TC1 | TC-007531 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS18_TC2 | TC-007532 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS18_TC3 | TC-007533 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS18_TC4 | TC-007534 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS18_TC5 | TC-007535 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS18_TC6 | TC-007536 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS18_TC7 | TC-007537 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR19_TS19 BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR19_TS19_TC1 | TC-007538 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS19_TC2 | TC-007539 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS19_TC3 | TC-007540 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS19_TC4 | TC-007541 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS19_TC5 | TC-007542 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR19_TS19_TC6 | TC-007543 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS19_TC7 | TC-007544 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR19_TS20 BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR19_TS20_TC1 | TC-007579 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry Required field Account Number omitted → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR19_TS20_TC2 | TC-007582 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry Required field Terminal Identifier sent empty → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR19_TS20_TC3 | TC-007545 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR19_TS20_TC4 | TC-007546 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved [Card Type 012] | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR19_TS20_TC5 | TC-007547 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved [Card Type 013] | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR19_TS20_TC6 | TC-007548 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS20_TC7 | TC-007549 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry on a POS terminal with offline pin → approved | pairwise | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR19_TS20_TC8 | TC-007551 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry sent with entry mode 10 (Credential on File, not supported) → declined (to confirm) | single_rule_broken | E | 1: 1 (FLAG) | pending_sme |

### BR19_TS21 BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR19_TS21_TC1 | TC-007585 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Local Date and Local Time one byte over its documented maximum length (10) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR19_TS21_TC2 | TC-007552 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR19_TS21_TC3 | TC-007553 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved [Card Type 012] | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR19_TS21_TC4 | TC-007554 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved [Card Type 013] | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR19_TS21_TC5 | TC-007555 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR19_TS21_TC6 | TC-007556 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry on a POS terminal with offline pin → approved | pairwise | E | 1: approved (any of 0) (INFER) | pending_sme |

### BR19_TS22 BUYPASS ATL105 Accel Debit Balance Inquiry – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR19_TS22_TC1 | TC-007558 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR19_TS22_TC2 | TC-007559 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 012] | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR19_TS22_TC3 | TC-007560 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 013] | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR19_TS22_TC4 | TC-007561 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR19_TS23 BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR19_TS23_TC1 | TC-007563 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS23_TC2 | TC-007564 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 012] (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS23_TC3 | TC-007565 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 013] (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS23_TC4 | TC-007566 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS23_TC5 | TC-007567 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR19_TS24 BUYPASS ATL105 Accel Debit Balance Inquiry – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR19_TS24_TC1 | TC-007568 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS24_TC2 | TC-007569 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved [Card Type 012] (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS24_TC3 | TC-007570 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved [Card Type 013] (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS24_TC4 | TC-007571 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS24_TC5 | TC-007572 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Chip Fallback Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR19_TS25 BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR19_TS25_TC1 | TC-007573 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS25_TC2 | TC-007574 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 012] (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS25_TC3 | TC-007575 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 013] (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR19_TS25_TC4 | TC-007576 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR19_TS25_TC5 | TC-007577 | BUYPASS ATL105 Accel Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

## Scenarios without test cases

- BR19_TS26 BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip
- BR19_TS27 BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip
- BR19_TS28 BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe
- BR19_TS29 BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe
- BR19_TS30 BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback
- BR19_TS31 BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR19_TS32 BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip
- BR19_TS33 BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip
- BR19_TS34 BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe
- BR19_TS35 BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe
- BR19_TS36 BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback
- BR19_TS37 BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device
- BR19_TS38 BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip
- BR19_TS39 BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip
- BR19_TS40 BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe
- BR19_TS41 BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe
- BR19_TS42 BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback
- BR19_TS43 BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR19_TS44 BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contact Chip
- BR19_TS45 BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contactless Chip
- BR19_TS46 BUYPASS ATL105 Accel Debit Merchandise Return – Magnetic Stripe
- BR19_TS47 BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Magnetic Stripe
- BR19_TS48 BUYPASS ATL105 Accel Debit Merchandise Return – Chip Fallback
- BR19_TS49 BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Mobile Commerce Device
- BR19_TS50 BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contact Chip
- BR19_TS51 BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contactless Chip
- BR19_TS52 BUYPASS ATL105 Accel Debit Balance Inquiry – Magnetic Stripe
- BR19_TS53 BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Magnetic Stripe
- BR19_TS54 BUYPASS ATL105 Accel Debit Balance Inquiry – Chip Fallback
- BR19_TS55 BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Mobile Commerce Device
- BR19_TS56 BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip
- BR19_TS57 BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip
- BR19_TS58 BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe
- BR19_TS59 BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe
- BR19_TS60 BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback
- BR19_TS61 BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR19_TS62 BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip
- BR19_TS63 BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip
- BR19_TS64 BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe
- BR19_TS65 BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe
- BR19_TS66 BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback
- BR19_TS67 BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device
- BR19_TS68 BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contact Chip
- BR19_TS69 BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contactless Chip
- BR19_TS70 BUYPASS ATL105 Accel Debit Merchandise Return – Magnetic Stripe
- BR19_TS71 BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Magnetic Stripe
- BR19_TS72 BUYPASS ATL105 Accel Debit Merchandise Return – Chip Fallback
- BR19_TS73 BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Mobile Commerce Device
- BR19_TS74 BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contact Chip
- BR19_TS75 BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contactless Chip
- BR19_TS76 BUYPASS ATL105 Accel Debit Balance Inquiry – Magnetic Stripe
- BR19_TS77 BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Magnetic Stripe
- BR19_TS78 BUYPASS ATL105 Accel Debit Balance Inquiry – Chip Fallback
- BR19_TS79 BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Mobile Commerce Device
- BR19_TS80 BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip
- BR19_TS81 BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip
- BR19_TS82 BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe
- BR19_TS83 BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe
- BR19_TS84 BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback
- BR19_TS85 BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR19_TS86 BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip
- BR19_TS87 BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip
- BR19_TS88 BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe
- BR19_TS89 BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe
- BR19_TS90 BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback
- BR19_TS91 BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device
- BR19_TS92 BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contact Chip
- BR19_TS93 BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contactless Chip
- BR19_TS94 BUYPASS ATL105 Accel Debit Merchandise Return – Magnetic Stripe
- BR19_TS95 BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Magnetic Stripe
- BR19_TS96 BUYPASS ATL105 Accel Debit Merchandise Return – Chip Fallback
- BR19_TS97 BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Mobile Commerce Device
- BR19_TS98 BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contact Chip
- BR19_TS99 BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contactless Chip
- BR19_TS100 BUYPASS ATL105 Accel Debit Balance Inquiry – Magnetic Stripe
- BR19_TS101 BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Magnetic Stripe
- BR19_TS102 BUYPASS ATL105 Accel Debit Balance Inquiry – Chip Fallback
- BR19_TS103 BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Mobile Commerce Device
- BR19_TS104 BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip
- BR19_TS105 BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip
- BR19_TS106 BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe
- BR19_TS107 BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe
- BR19_TS108 BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback
- BR19_TS109 BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR19_TS110 BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip
- BR19_TS111 BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip
- BR19_TS112 BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe
- BR19_TS113 BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe
- BR19_TS114 BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback
- BR19_TS115 BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device
- BR19_TS116 BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contact Chip
- BR19_TS117 BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contactless Chip
- BR19_TS118 BUYPASS ATL105 Accel Debit Merchandise Return – Magnetic Stripe
- BR19_TS119 BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Magnetic Stripe
- BR19_TS120 BUYPASS ATL105 Accel Debit Merchandise Return – Chip Fallback
- BR19_TS121 BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Mobile Commerce Device
- BR19_TS122 BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip
- BR19_TS123 BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip
- BR19_TS124 BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe
- BR19_TS125 BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe
- BR19_TS126 BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback
- BR19_TS127 BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR19_TS128 BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip
- BR19_TS129 BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip
- BR19_TS130 BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe
- BR19_TS131 BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe
- BR19_TS132 BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback
- BR19_TS133 BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR19_TS134 BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip
- BR19_TS135 BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip
- BR19_TS136 BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe
- BR19_TS137 BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe
- BR19_TS138 BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback
- BR19_TS139 BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device
- BR19_TS140 BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contact Chip
- BR19_TS141 BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contactless Chip
- BR19_TS142 BUYPASS ATL105 Accel Debit Merchandise Return – Magnetic Stripe
- BR19_TS143 BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Magnetic Stripe
- BR19_TS144 BUYPASS ATL105 Accel Debit Merchandise Return – Chip Fallback
- BR19_TS145 BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Mobile Commerce Device
- BR19_TS146 BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contact Chip
- BR19_TS147 BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contactless Chip
- BR19_TS148 BUYPASS ATL105 Accel Debit Balance Inquiry – Magnetic Stripe
- BR19_TS149 BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Magnetic Stripe
- BR19_TS150 BUYPASS ATL105 Accel Debit Balance Inquiry – Chip Fallback
- BR19_TS151 BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Mobile Commerce Device
- BR19_TS152 BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contact Chip
- BR19_TS153 BUYPASS ATL105 Accel Debit Purchase/Capture – EMV Contactless Chip
- BR19_TS154 BUYPASS ATL105 Accel Debit Purchase/Capture – Magnetic Stripe
- BR19_TS155 BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Magnetic Stripe
- BR19_TS156 BUYPASS ATL105 Accel Debit Purchase/Capture – Chip Fallback
- BR19_TS157 BUYPASS ATL105 Accel Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR19_TS158 BUYPASS ATL105 Accel Debit Authorization Only – EMV Contact Chip
- BR19_TS159 BUYPASS ATL105 Accel Debit Authorization Only – EMV Contactless Chip
- BR19_TS160 BUYPASS ATL105 Accel Debit Authorization Only – Magnetic Stripe
- BR19_TS161 BUYPASS ATL105 Accel Debit Authorization Only – Contactless Magnetic Stripe
- BR19_TS162 BUYPASS ATL105 Accel Debit Authorization Only – Chip Fallback
- BR19_TS163 BUYPASS ATL105 Accel Debit Authorization Only – Contactless Mobile Commerce Device
- BR19_TS164 BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contact Chip
- BR19_TS165 BUYPASS ATL105 Accel Debit Merchandise Return – EMV Contactless Chip
- BR19_TS166 BUYPASS ATL105 Accel Debit Merchandise Return – Magnetic Stripe
- BR19_TS167 BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Magnetic Stripe
- BR19_TS168 BUYPASS ATL105 Accel Debit Merchandise Return – Chip Fallback
- BR19_TS169 BUYPASS ATL105 Accel Debit Merchandise Return – Contactless Mobile Commerce Device
- BR19_TS170 BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contact Chip
- BR19_TS171 BUYPASS ATL105 Accel Debit Balance Inquiry – EMV Contactless Chip
- BR19_TS172 BUYPASS ATL105 Accel Debit Balance Inquiry – Magnetic Stripe
- BR19_TS173 BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Magnetic Stripe
- BR19_TS174 BUYPASS ATL105 Accel Debit Balance Inquiry – Chip Fallback
- BR19_TS175 BUYPASS ATL105 Accel Debit Balance Inquiry – Contactless Mobile Commerce Device

## Planned but not generated

- BR19_TS1 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR19_TS1 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR19_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 44 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS2 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR19_TS2 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR19_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 58 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS3 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR19_TS3 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR19_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 61 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS4 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR19_TS4 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR19_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 61 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS5 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR19_TS5 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR19_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 61 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS6 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR19_TS6 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR19_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 62 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS7 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR19_TS7 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR19_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 60 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 114 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 115 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 118 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 118 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 118 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 118 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS14 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR19_TS14 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR19_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 125 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS15 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR19_TS15 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR19_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 127 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS16 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR19_TS16 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR19_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 128 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS17 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR19_TS17 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR19_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 128 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS18 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR19_TS18 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR19_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 128 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS19 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR19_TS19 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR19_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 128 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS20 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR19_TS20 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR19_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 129 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS21 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR19_TS21 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR19_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 130 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS22 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR19_TS22 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR19_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 131 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS23 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR19_TS23 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR19_TS23 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS23 : TEMPLATE_NOT_FOR_SCENARIO: 131 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS24 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR19_TS24 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR19_TS24 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS24 : TEMPLATE_NOT_FOR_SCENARIO: 131 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS25 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR19_TS25 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR19_TS25 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS25 : TEMPLATE_NOT_FOR_SCENARIO: 131 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS26 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR19_TS26 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR19_TS26 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS26 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS27 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR19_TS27 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR19_TS27 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS27 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS28 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR19_TS28 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR19_TS28 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS28 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS29 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR19_TS29 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR19_TS29 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS29 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS30 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR19_TS30 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR19_TS30 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS30 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS31 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR19_TS31 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR19_TS31 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS31 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS32 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR19_TS32 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR19_TS32 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS32 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS33 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR19_TS33 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR19_TS33 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS33 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS34 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR19_TS34 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR19_TS34 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS34 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS35 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR19_TS35 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR19_TS35 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS35 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS36 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR19_TS36 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR19_TS36 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS36 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS37 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR19_TS37 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR19_TS37 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS37 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS38 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS38 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS38 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS38 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS39 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS39 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS39 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS39 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS40 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS40 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS40 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS40 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS41 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS41 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS41 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS41 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS42 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS42 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS42 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS42 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS43 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS43 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS43 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS43 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS44 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS44 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS44 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS44 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS45 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS45 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS45 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS45 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS46 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS46 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS46 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS46 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS47 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS47 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS47 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS47 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS48 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS48 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS48 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS48 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS49 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS49 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS49 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS49 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS50 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS50 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS50 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS50 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS51 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS51 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS51 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS51 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS52 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS52 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS52 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS52 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS53 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS53 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS53 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS53 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS54 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS54 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS54 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS54 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS55 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS55 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR19_TS55 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS55 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS104 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS104 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS104 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS104 : TEMPLATE_NOT_FOR_SCENARIO: 6 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS105 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS105 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS105 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS105 : TEMPLATE_NOT_FOR_SCENARIO: 6 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS106 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS106 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS106 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS106 : TEMPLATE_NOT_FOR_SCENARIO: 6 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS107 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS107 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS107 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS107 : TEMPLATE_NOT_FOR_SCENARIO: 6 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS108 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS108 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS108 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS108 : TEMPLATE_NOT_FOR_SCENARIO: 6 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS109 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS109 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS109 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS109 : TEMPLATE_NOT_FOR_SCENARIO: 6 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS110 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS110 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS110 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS110 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS111 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS111 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS111 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS111 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS112 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS112 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS112 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS112 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS113 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS113 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS113 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS113 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS114 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS114 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS114 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS114 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS115 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS115 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS115 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS115 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS116 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS116 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS116 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS116 : TEMPLATE_NOT_FOR_SCENARIO: 13 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS117 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS117 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS117 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS117 : TEMPLATE_NOT_FOR_SCENARIO: 13 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS118 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS118 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS118 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS118 : TEMPLATE_NOT_FOR_SCENARIO: 13 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS119 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS119 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS119 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS119 : TEMPLATE_NOT_FOR_SCENARIO: 13 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS120 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS120 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS120 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS120 : TEMPLATE_NOT_FOR_SCENARIO: 13 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS121 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS121 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR19_TS121 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS121 : TEMPLATE_NOT_FOR_SCENARIO: 13 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS122 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR19_TS122 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR19_TS122 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS122 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS123 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR19_TS123 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR19_TS123 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS123 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS124 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR19_TS124 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR19_TS124 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS124 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS125 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR19_TS125 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR19_TS125 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS125 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS126 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR19_TS126 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR19_TS126 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS126 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS127 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR19_TS127 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR19_TS127 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR19_TS127 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR19_TS56 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS57 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS58 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS59 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS60 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS61 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS62 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS63 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS64 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS65 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS66 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS67 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS68 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS69 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS70 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS71 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS72 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS73 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS74 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS75 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS76 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS77 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS78 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS79 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS80 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS81 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS82 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS83 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS84 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS85 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS86 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS87 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS88 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS89 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS90 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS91 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS92 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS93 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS94 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS95 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS96 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS97 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS98 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS99 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS100 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS101 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS102 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS103 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS128 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS129 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS130 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS131 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS132 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS133 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS134 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS135 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS136 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS137 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS138 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS139 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS140 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS141 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS142 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS143 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS144 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS145 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS146 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS147 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS148 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS149 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS150 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS151 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS152 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS153 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS154 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS155 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS156 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS157 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS158 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS159 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS160 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS161 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS162 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS163 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS164 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS165 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS166 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS167 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS168 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS169 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS170 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS171 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS172 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS173 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS174 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR19_TS175 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

26 of 26 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (54)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACT@MCC_5542 | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542 |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_CONTACTLESS@MCC_5542 | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542 |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-PURCHASE-MAGSTRIPE@MCC_5542 | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542 |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542 |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-PURCHASE-EMV_FALLBACK@MCC_5542 | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542 |
| scenario_without_test_cases | TS-ATL105-DEBIT-ACCEL-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542 |

## Validation findings

- T3_entry_lifecycle: TC-007211 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007212 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007213 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007214 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007216 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007216 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007217 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007217 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007218 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007219 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007219 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007219 step 4: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007220 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007221 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-007366 step 1: required Segment 123 not populated
- T3_entry_lifecycle: TC-007432 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007433 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007434 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007434 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007435 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007435 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007436 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007437 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007438 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007440 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007440 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007441 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007442 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007444 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007520 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-007521 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
