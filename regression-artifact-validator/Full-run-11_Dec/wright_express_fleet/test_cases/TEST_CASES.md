# Test cases - BR78 BUYPASS ATL105 Wright Express Fleet

Build `full-atl105-bc9cf21615`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 154 |
| Test cases | 260 |
| By status | pending_sme: 260 |
| By polarity | Positive: 228, Negative: 32 |
| Verification | PASS: 260 |
| Verification level | PASS_WITH_ADVISORIES: 260 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 185, ASSERT: 60, INFER: 15 |
| Scenarios with test cases | 24 / 154 |
| Validation | 16 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 69 |
| decision_table Decision table | 41 |
| valid_flow Valid flow | 67 |
| running_total Running total / state | 35 |
| response_check Response / oracle check | 33 |
| pairwise Interaction (pairwise) | 4 |
| single_rule_broken Single rule broken | 11 |

## BR78 BUYPASS ATL105 Wright Express Fleet


### BR78_TS1 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR78_TS1_TC1 | TC-021432 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined | single_rule_broken | EMV Financial Transaction Request | 1 (FLAG) | pending_sme |
| BR78_TS1_TC2 | TC-021081 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR78_TS1_TC3 | TC-021083 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS1_TC4 | TC-021084 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS1_TC5 | TC-021085 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS1_TC6 | TC-021086 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS1_TC7 | TC-021088 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS1_TC8 | TC-021089 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS1_TC9 | TC-021095 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR78_TS1_TC10 | TC-021096 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR78_TS1_TC11 | TC-021097 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS1_TC12 | TC-021098 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS1_TC13 | TC-021099 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides | decision_table | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR78_TS1_TC14 | TC-021100 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fleet Data Segment sent → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR78_TS1_TC15 | TC-021104 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS1_TC16 | TC-021105 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | pending_sme |
| BR78_TS1_TC17 | TC-021106 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR78_TS1_TC18 | TC-021107 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR78_TS1_TC19 | TC-021108 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR78_TS1_TC20 | TC-021109 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR78_TS1_TC21 | TC-021110 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR78_TS1_TC22 | TC-021114 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS1_TC23 | TC-021116 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS1_TC24 | TC-021117 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS1_TC25 | TC-021118 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS1_TC26 | TC-021119 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Time-out Reversal (support to confirm) → outcome awaits SME | happy_path | Z | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS1_TC27 | TC-021120 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Cancellation (support to confirm) → outcome awaits SME | happy_path | S | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS1_TC28 | TC-021121 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Balance Inquiry (support to confirm) → outcome awaits SME | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS1_TC29 | TC-021122 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR78_TS2 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR78_TS2_TC1 | TC-021431 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Terminal Identifier one byte over its documented maximum length (22) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR78_TS2_TC2 | TC-021123 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR78_TS2_TC3 | TC-021125 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS2_TC4 | TC-021126 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS2_TC5 | TC-021127 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS2_TC6 | TC-021128 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS2_TC7 | TC-021130 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS2_TC8 | TC-021131 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS2_TC9 | TC-021136 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR78_TS2_TC10 | TC-021137 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS2_TC11 | TC-021138 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS2_TC12 | TC-021139 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fleet Data Segment sent → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR78_TS2_TC13 | TC-021143 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR78_TS2_TC14 | TC-021144 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR78_TS2_TC15 | TC-021145 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR78_TS2_TC16 | TC-021146 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR78_TS2_TC17 | TC-021147 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR78_TS2_TC18 | TC-021151 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS2_TC19 | TC-021153 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR78_TS3 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR78_TS3_TC1 | TC-021154 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR78_TS3_TC2 | TC-021156 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS3_TC3 | TC-021157 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS3_TC4 | TC-021158 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS3_TC5 | TC-021159 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS3_TC6 | TC-021161 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS3_TC7 | TC-021162 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS3_TC8 | TC-021168 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR78_TS3_TC9 | TC-021169 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS3_TC10 | TC-021170 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS3_TC11 | TC-021171 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR78_TS3_TC12 | TC-021174 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR78_TS3_TC13 | TC-021175 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR78_TS3_TC14 | TC-021176 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR78_TS3_TC15 | TC-021177 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR78_TS3_TC16 | TC-021178 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR78_TS3_TC17 | TC-021182 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR78_TS3_TC18 | TC-021184 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR78_TS4 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR78_TS4_TC1 | TC-021185 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS4_TC2 | TC-021187 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS4_TC3 | TC-021188 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS4_TC4 | TC-021189 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS4_TC5 | TC-021190 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS4_TC6 | TC-021192 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS4_TC7 | TC-021193 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS4_TC8 | TC-021198 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS4_TC9 | TC-021199 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS4_TC10 | TC-021200 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS4_TC11 | TC-021201 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS4_TC12 | TC-021204 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS4_TC13 | TC-021205 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS4_TC14 | TC-021206 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS4_TC15 | TC-021207 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR78_TS4_TC16 | TC-021208 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS4_TC17 | TC-021211 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS4_TC18 | TC-021212 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS4_TC19 | TC-021214 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR78_TS5 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR78_TS5_TC1 | TC-021215 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS5_TC2 | TC-021217 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS5_TC3 | TC-021218 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS5_TC4 | TC-021219 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS5_TC5 | TC-021220 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS5_TC6 | TC-021222 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS5_TC7 | TC-021223 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS5_TC8 | TC-021229 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS5_TC9 | TC-021230 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS5_TC10 | TC-021231 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS5_TC11 | TC-021232 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS5_TC12 | TC-021235 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS5_TC13 | TC-021236 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS5_TC14 | TC-021237 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS5_TC15 | TC-021238 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS5_TC16 | TC-021239 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR78_TS5_TC17 | TC-021240 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS5_TC18 | TC-021243 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS5_TC19 | TC-021244 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS5_TC20 | TC-021246 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR78_TS6 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR78_TS6_TC1 | TC-021247 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS6_TC2 | TC-021249 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS6_TC3 | TC-021250 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS6_TC4 | TC-021251 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS6_TC5 | TC-021252 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS6_TC6 | TC-021254 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS6_TC7 | TC-021255 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS6_TC8 | TC-021260 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS6_TC9 | TC-021261 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS6_TC10 | TC-021262 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS6_TC11 | TC-021263 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS6_TC12 | TC-021266 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS6_TC13 | TC-021267 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS6_TC14 | TC-021268 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS6_TC15 | TC-021269 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR78_TS6_TC16 | TC-021270 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS6_TC17 | TC-021273 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS6_TC18 | TC-021274 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS6_TC19 | TC-021276 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR78_TS7 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR78_TS7_TC1 | TC-021277 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS7_TC2 | TC-021279 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS7_TC3 | TC-021280 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS7_TC4 | TC-021281 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS7_TC5 | TC-021282 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS7_TC6 | TC-021284 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS7_TC7 | TC-021285 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS7_TC8 | TC-021290 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS7_TC9 | TC-021291 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS7_TC10 | TC-021292 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS7_TC11 | TC-021293 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS7_TC12 | TC-021296 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS7_TC13 | TC-021297 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS7_TC14 | TC-021298 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS7_TC15 | TC-021299 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS7_TC16 | TC-021300 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR78_TS7_TC17 | TC-021301 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS7_TC18 | TC-021304 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS7_TC19 | TC-021305 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS7_TC20 | TC-021307 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR78_TS8 BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR78_TS8_TC1 | TC-021308 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR78_TS8_TC2 | TC-021309 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only with Fleet Data Segment sent → approved (to confirm) | decision_table | 3 | 1: 2 (FLAG) | pending_sme |
| BR78_TS8_TC3 | TC-021310 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR78_TS8_TC4 | TC-021311 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR78_TS8_TC5 | TC-021312 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR78_TS8_TC6 | TC-021313 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR78_TS8_TC7 | TC-021314 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR78_TS8_TC8 | TC-021315 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR78_TS8_TC9 | TC-021316 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR78_TS8_TC10 | TC-021317 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR78_TS8_TC11 | TC-021318 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved | pairwise | 3 | 1: 2 (ASSERT) | pending_sme |
| BR78_TS8_TC12 | TC-021320 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR78_TS9 BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR78_TS9_TC1 | TC-021425 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only Product Code contains a character outside its character type (N) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR78_TS9_TC2 | TC-021322 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR78_TS9_TC3 | TC-021323 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only with Fleet Data Segment sent → approved (to confirm) | decision_table | 3 | 1: 2 (FLAG) | pending_sme |
| BR78_TS9_TC4 | TC-021324 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR78_TS9_TC5 | TC-021325 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR78_TS9_TC6 | TC-021326 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR78_TS9_TC7 | TC-021327 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR78_TS9_TC8 | TC-021328 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR78_TS9_TC9 | TC-021329 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR78_TS9_TC10 | TC-021330 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR78_TS9_TC11 | TC-021331 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR78_TS9_TC12 | TC-021332 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved | pairwise | 3 | 1: 2 (ASSERT) | pending_sme |
| BR78_TS9_TC13 | TC-021333 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR78_TS10 BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR78_TS10_TC1 | TC-021335 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR78_TS10_TC2 | TC-021336 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) | decision_table | 3 | 1: 2 (FLAG) | pending_sme |
| BR78_TS10_TC3 | TC-021337 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR78_TS10_TC4 | TC-021338 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR78_TS10_TC5 | TC-021339 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR78_TS10_TC6 | TC-021340 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR78_TS10_TC7 | TC-021341 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR78_TS10_TC8 | TC-021342 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR78_TS10_TC9 | TC-021344 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR78_TS11 BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR78_TS11_TC1 | TC-021346 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS11_TC2 | TC-021347 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS11_TC3 | TC-021348 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS11_TC4 | TC-021349 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR78_TS11_TC5 | TC-021350 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS11_TC6 | TC-021351 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS11_TC7 | TC-021352 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR78_TS11_TC8 | TC-021353 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS11_TC9 | TC-021354 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS11_TC10 | TC-021355 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR78_TS12 BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR78_TS12_TC1 | TC-021356 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS12_TC2 | TC-021357 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS12_TC3 | TC-021358 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS12_TC4 | TC-021359 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR78_TS12_TC5 | TC-021360 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS12_TC6 | TC-021361 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS12_TC7 | TC-021362 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR78_TS12_TC8 | TC-021363 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS12_TC9 | TC-021365 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS12_TC10 | TC-021366 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR78_TS13 BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR78_TS13_TC1 | TC-021367 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS13_TC2 | TC-021368 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS13_TC3 | TC-021369 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS13_TC4 | TC-021370 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR78_TS13_TC5 | TC-021371 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS13_TC6 | TC-021372 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS13_TC7 | TC-021373 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR78_TS13_TC8 | TC-021374 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS13_TC9 | TC-021375 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS13_TC10 | TC-021376 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR78_TS14 BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR78_TS14_TC1 | TC-021377 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS14_TC2 | TC-021378 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS14_TC3 | TC-021379 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS14_TC4 | TC-021380 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR78_TS14_TC5 | TC-021381 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS14_TC6 | TC-021382 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS14_TC7 | TC-021383 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR78_TS14_TC8 | TC-021384 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS14_TC9 | TC-021385 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS14_TC10 | TC-021386 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR78_TS15 BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR78_TS15_TC1 | TC-021426 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return Required field Account Number omitted → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR78_TS15_TC2 | TC-021433 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return Approval Number contains a character outside its character type (AN) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR78_TS15_TC3 | TC-021430 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return EMV Card Sequence Number value not in its documented valid values → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR78_TS15_TC4 | TC-021387 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR78_TS15_TC5 | TC-021388 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved | valid_flow | 7 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR78_TS15_TC6 | TC-021389 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved | valid_flow | 7 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR78_TS15_TC7 | TC-021390 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR78_TS15_TC8 | TC-021391 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm) | pairwise | 7 | 1: 0 (FLAG) | pending_sme |
| BR78_TS15_TC9 | TC-021393 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm) | single_rule_broken | 7 -> U | 1: 0 (ASSERT) ; 2: 1 (FLAG) | pending_sme |

### BR78_TS16 BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR78_TS16_TC1 | TC-021394 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR78_TS16_TC2 | TC-021395 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved | valid_flow | 7 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR78_TS16_TC3 | TC-021396 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved | valid_flow | 7 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR78_TS16_TC4 | TC-021397 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR78_TS16_TC5 | TC-021398 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm) | pairwise | 7 | 1: 0 (FLAG) | pending_sme |

### BR78_TS17 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR78_TS17_TC1 | TC-021400 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR78_TS17_TC2 | TC-021401 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved | valid_flow | 7 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR78_TS17_TC3 | TC-021402 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved | valid_flow | 7 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR78_TS17_TC4 | TC-021403 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR78_TS18 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR78_TS18_TC1 | TC-021405 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS18_TC2 | TC-021406 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS18_TC3 | TC-021407 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS18_TC4 | TC-021408 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS18_TC5 | TC-021409 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR78_TS19 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR78_TS19_TC1 | TC-021410 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS19_TC2 | TC-021411 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS19_TC3 | TC-021412 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS19_TC4 | TC-021413 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS19_TC5 | TC-021414 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR78_TS20 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR78_TS20_TC1 | TC-021415 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS20_TC2 | TC-021416 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS20_TC3 | TC-021417 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS20_TC4 | TC-021418 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS20_TC5 | TC-021419 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR78_TS21 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR78_TS21_TC1 | TC-021420 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR78_TS21_TC2 | TC-021421 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS21_TC3 | TC-021422 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS21_TC4 | TC-021423 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR78_TS21_TC5 | TC-021424 | BUYPASS ATL105 Wright Express Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR78_TS92 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR78_TS92_TC1 | TC-021428 | BUYPASS ATL105 Wright Express Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Driver/Identification Number one byte over its documented maximum length (10) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR78_TS92_TC2 | TC-021434 | BUYPASS ATL105 Wright Express Fleet SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Payment Tender Type sent empty → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |

### BR78_TS93 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR78_TS93_TC1 | TC-021427 | BUYPASS ATL105 Wright Express Fleet SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Driver/Identification Number contains a character outside its character type (N) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |

### BR78_TS106 BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR78_TS106_TC1 | TC-021429 | BUYPASS ATL105 Wright Express Fleet SAMPLE Petroleum POS EMV Contact Chip Merchandise Return Required field Product Code sent empty → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |

## Scenarios without test cases

- BR78_TS22 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip
- BR78_TS23 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip
- BR78_TS24 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe
- BR78_TS25 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR78_TS26 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed
- BR78_TS27 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback
- BR78_TS28 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR78_TS29 BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip
- BR78_TS30 BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip
- BR78_TS31 BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe
- BR78_TS32 BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe
- BR78_TS33 BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed
- BR78_TS34 BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback
- BR78_TS35 BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device
- BR78_TS36 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip
- BR78_TS37 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip
- BR78_TS38 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe
- BR78_TS39 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR78_TS40 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed
- BR78_TS41 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback
- BR78_TS42 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR78_TS43 BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip
- BR78_TS44 BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contactless Chip
- BR78_TS45 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe
- BR78_TS46 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe
- BR78_TS47 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed
- BR78_TS48 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback
- BR78_TS49 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device
- BR78_TS50 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip
- BR78_TS51 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip
- BR78_TS52 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe
- BR78_TS53 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR78_TS54 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed
- BR78_TS55 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback
- BR78_TS56 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR78_TS57 BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip
- BR78_TS58 BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip
- BR78_TS59 BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe
- BR78_TS60 BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe
- BR78_TS61 BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed
- BR78_TS62 BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback
- BR78_TS63 BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device
- BR78_TS64 BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip
- BR78_TS65 BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contactless Chip
- BR78_TS66 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe
- BR78_TS67 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe
- BR78_TS68 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed
- BR78_TS69 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback
- BR78_TS70 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device
- BR78_TS71 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip
- BR78_TS72 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip
- BR78_TS73 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe
- BR78_TS74 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR78_TS75 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed
- BR78_TS76 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback
- BR78_TS77 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR78_TS78 BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip
- BR78_TS79 BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip
- BR78_TS80 BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe
- BR78_TS81 BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe
- BR78_TS82 BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed
- BR78_TS83 BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback
- BR78_TS84 BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device
- BR78_TS85 BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip
- BR78_TS86 BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contactless Chip
- BR78_TS87 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe
- BR78_TS88 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe
- BR78_TS89 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed
- BR78_TS90 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback
- BR78_TS91 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device
- BR78_TS94 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe
- BR78_TS95 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR78_TS96 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed
- BR78_TS97 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback
- BR78_TS98 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR78_TS99 BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip
- BR78_TS100 BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip
- BR78_TS101 BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe
- BR78_TS102 BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe
- BR78_TS103 BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed
- BR78_TS104 BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback
- BR78_TS105 BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device
- BR78_TS107 BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contactless Chip
- BR78_TS108 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe
- BR78_TS109 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe
- BR78_TS110 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed
- BR78_TS111 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback
- BR78_TS112 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device
- BR78_TS113 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip
- BR78_TS114 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip
- BR78_TS115 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe
- BR78_TS116 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR78_TS117 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed
- BR78_TS118 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback
- BR78_TS119 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR78_TS120 BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip
- BR78_TS121 BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip
- BR78_TS122 BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe
- BR78_TS123 BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe
- BR78_TS124 BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed
- BR78_TS125 BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback
- BR78_TS126 BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device
- BR78_TS127 BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip
- BR78_TS128 BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contactless Chip
- BR78_TS129 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe
- BR78_TS130 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe
- BR78_TS131 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed
- BR78_TS132 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback
- BR78_TS133 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device
- BR78_TS134 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip
- BR78_TS135 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip
- BR78_TS136 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe
- BR78_TS137 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR78_TS138 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed
- BR78_TS139 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback
- BR78_TS140 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR78_TS141 BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip
- BR78_TS142 BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip
- BR78_TS143 BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe
- BR78_TS144 BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe
- BR78_TS145 BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed
- BR78_TS146 BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback
- BR78_TS147 BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device
- BR78_TS148 BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip
- BR78_TS149 BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contactless Chip
- BR78_TS150 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe
- BR78_TS151 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe
- BR78_TS152 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed
- BR78_TS153 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback
- BR78_TS154 BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device

## Planned but not generated

- BR78_TS1 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR78_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 33 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS2 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR78_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 45 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS3 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR78_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 47 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS4 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR78_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 48 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS5 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR78_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 47 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS6 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR78_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 48 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS7 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR78_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 49 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 100 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 101 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 103 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 104 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 103 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 104 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 104 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS15 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR78_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 106 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS16 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR78_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 108 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS17 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR78_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 109 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS18 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR78_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 109 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS19 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR78_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 109 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS20 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR78_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 109 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS21 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR78_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 109 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS22 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR78_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS23 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR78_TS23 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS23 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS24 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR78_TS24 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS24 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS25 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR78_TS25 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS25 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS26 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR78_TS26 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS26 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS27 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR78_TS27 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS27 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS28 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR78_TS28 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS28 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS29 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR78_TS29 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS29 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS30 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR78_TS30 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS30 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS31 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR78_TS31 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS31 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS32 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR78_TS32 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS32 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS33 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR78_TS33 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS33 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS34 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR78_TS34 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS34 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS35 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR78_TS35 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS35 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS36 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR78_TS36 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS36 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS37 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR78_TS37 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS37 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS38 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR78_TS38 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS38 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS39 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR78_TS39 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS39 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS40 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR78_TS40 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS40 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS41 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR78_TS41 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS41 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS42 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR78_TS42 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS42 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS43 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR78_TS43 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS43 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS44 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR78_TS44 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS44 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS45 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR78_TS45 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS45 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS46 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR78_TS46 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS46 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS47 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR78_TS47 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS47 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS48 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR78_TS48 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS48 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS49 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR78_TS49 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS49 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS92 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR78_TS92 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS92 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS93 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR78_TS93 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS93 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS94 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR78_TS94 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS94 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS95 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR78_TS95 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS95 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS96 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR78_TS96 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS96 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS97 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR78_TS97 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS97 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS98 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR78_TS98 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS98 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS99 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR78_TS99 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS99 : TEMPLATE_NOT_FOR_SCENARIO: 22 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS100 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR78_TS100 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS100 : TEMPLATE_NOT_FOR_SCENARIO: 23 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS101 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR78_TS101 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS101 : TEMPLATE_NOT_FOR_SCENARIO: 22 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS102 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR78_TS102 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS102 : TEMPLATE_NOT_FOR_SCENARIO: 23 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS103 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR78_TS103 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS103 : TEMPLATE_NOT_FOR_SCENARIO: 22 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS104 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR78_TS104 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS104 : TEMPLATE_NOT_FOR_SCENARIO: 23 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS105 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR78_TS105 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS105 : TEMPLATE_NOT_FOR_SCENARIO: 23 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS106 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR78_TS106 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS106 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS107 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR78_TS107 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS107 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS108 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR78_TS108 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS108 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS109 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR78_TS109 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS109 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS110 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR78_TS110 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS110 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS111 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR78_TS111 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS111 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS112 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR78_TS112 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR78_TS112 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR78_TS50 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS51 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS52 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS53 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS54 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS55 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS56 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS57 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS58 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS59 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS60 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS61 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS62 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS63 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS64 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS65 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS66 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS67 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS68 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS69 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS70 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS71 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS72 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS73 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS74 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS75 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS76 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS77 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS78 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS79 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS80 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS81 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS82 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS83 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS84 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS85 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS86 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS87 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS88 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS89 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS90 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS91 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS113 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS114 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS115 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS116 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS117 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS118 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS119 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS120 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS121 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS122 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS123 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS124 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS125 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS126 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS127 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS128 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS129 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS130 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS131 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS132 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS133 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS134 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS135 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS136 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS137 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS138 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS139 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS140 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS141 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS142 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS143 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS144 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS145 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS146 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS147 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS148 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS149 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS150 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS151 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS152 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS153 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS154 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR78_TS92 G-DT-442cafb798: RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies is disputed (an SME question)
- BR78_TS93 G-DT-442cafb798: RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies is disputed (an SME question)
- BR78_TS94 G-DT-442cafb798: RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies is disputed (an SME question)
- BR78_TS95 G-DT-442cafb798: RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies is disputed (an SME question)
- BR78_TS96 G-DT-442cafb798: RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies is disputed (an SME question)
- BR78_TS97 G-DT-442cafb798: RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies is disputed (an SME question)
- BR78_TS98 G-DT-442cafb798: RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies is disputed (an SME question)

## Follow-on legs (reversal / void / cancellation ...)

7 of 7 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (46)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL@PETROLEUM-ATTENDED | RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |

## Validation findings

- T3_entry_lifecycle: TC-021174 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-021175 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-021177 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-021296 step 1: required Segment 123 not populated
- T3_entry_lifecycle: TC-021337 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-021338 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-021338 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-021339 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-021340 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-021341 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-021344 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-021401 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-021402 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- no_baseline: scenario TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED (BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip) has test cases but no positive baseline
- no_baseline: scenario TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED (BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip) has test cases but no positive baseline
- no_baseline: scenario TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED (BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip) has test cases but no positive baseline
