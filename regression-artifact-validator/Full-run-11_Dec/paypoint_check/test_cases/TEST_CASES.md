# Test cases - BR53 BUYPASS ATL105 PayPoint Check

Build `full-atl105-b367ac8ffb`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 60 |
| Test cases | 105 |
| By status | pending_sme: 105 |
| By polarity | Positive: 92, Negative: 13 |
| Verification | PASS: 105 |
| Verification level | PASS_WITH_ADVISORIES: 105 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 87, ASSERT: 15, INFER: 3 |
| Scenarios with test cases | 9 / 60 |
| Validation | 7 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 36 |
| decision_table Decision table | 21 |
| valid_flow Valid flow | 16 |
| running_total Running total / state | 12 |
| response_check Response / oracle check | 18 |
| single_rule_broken Single rule broken | 2 |

## BR53 BUYPASS ATL105 PayPoint Check


### BR53_TS1 BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR53_TS1_TC1 | TC-015561 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR53_TS1_TC2 | TC-015563 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR53_TS1_TC3 | TC-015564 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR53_TS1_TC4 | TC-015565 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR53_TS1_TC5 | TC-015567 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR53_TS1_TC6 | TC-015568 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR53_TS1_TC7 | TC-015573 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR53_TS1_TC8 | TC-015574 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR53_TS1_TC9 | TC-015575 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR53_TS1_TC10 | TC-015576 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR53_TS1_TC11 | TC-015577 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Check Data Segment sent → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR53_TS1_TC12 | TC-015578 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR53_TS1_TC13 | TC-015579 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | pending_sme |
| BR53_TS1_TC14 | TC-015580 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR53_TS1_TC15 | TC-015581 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR53_TS1_TC16 | TC-015585 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR53_TS1_TC17 | TC-015587 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR53_TS1_TC18 | TC-015588 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS1_TC19 | TC-015589 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS1_TC20 | TC-015590 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → outcome awaits SME | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS1_TC21 | TC-015591 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME | happy_path | 8 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS1_TC22 | TC-015592 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME | happy_path | Z | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS1_TC23 | TC-015593 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME | happy_path | S | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS1_TC24 | TC-015594 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS1_TC25 | TC-015595 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR53_TS2 BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR53_TS2_TC1 | TC-015596 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS2_TC2 | TC-015598 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS2_TC3 | TC-015599 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS2_TC4 | TC-015600 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS2_TC5 | TC-015602 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS2_TC6 | TC-015603 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS2_TC7 | TC-015608 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS2_TC8 | TC-015609 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS2_TC9 | TC-015610 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS2_TC10 | TC-015611 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Check Data Segment sent → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS2_TC11 | TC-015612 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR53_TS2_TC12 | TC-015613 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR53_TS2_TC13 | TC-015616 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS2_TC14 | TC-015617 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS2_TC15 | TC-015619 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR53_TS3 BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR53_TS3_TC1 | TC-015620 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS3_TC2 | TC-015622 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS3_TC3 | TC-015623 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS3_TC4 | TC-015624 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS3_TC5 | TC-015626 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS3_TC6 | TC-015627 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS3_TC7 | TC-015632 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS3_TC8 | TC-015633 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS3_TC9 | TC-015634 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS3_TC10 | TC-015635 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Check Data Segment sent → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS3_TC11 | TC-015636 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS3_TC12 | TC-015637 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR53_TS3_TC13 | TC-015638 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR53_TS3_TC14 | TC-015641 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS3_TC15 | TC-015642 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS3_TC16 | TC-015644 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR53_TS4 BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR53_TS4_TC1 | TC-015645 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS4_TC2 | TC-015647 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS4_TC3 | TC-015648 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS4_TC4 | TC-015649 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS4_TC5 | TC-015651 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS4_TC6 | TC-015652 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS4_TC7 | TC-015657 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS4_TC8 | TC-015658 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS4_TC9 | TC-015659 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS4_TC10 | TC-015660 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Check Data Segment sent → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS4_TC11 | TC-015661 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS4_TC12 | TC-015662 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR53_TS4_TC13 | TC-015663 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR53_TS4_TC14 | TC-015666 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS4_TC15 | TC-015667 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS4_TC16 | TC-015669 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR53_TS5 BUYPASS ATL105 PayPoint Check Authorization Only – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR53_TS5_TC1 | TC-015670 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR53_TS5_TC2 | TC-015671 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR53_TS5_TC3 | TC-015672 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR53_TS5_TC4 | TC-015673 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR53_TS5_TC5 | TC-015674 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR53_TS5_TC6 | TC-015675 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR53_TS5_TC7 | TC-015676 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR53_TS6 BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR53_TS6_TC1 | TC-015678 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS6_TC2 | TC-015679 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR53_TS6_TC3 | TC-015680 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR53_TS6_TC4 | TC-015681 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR53_TS6_TC5 | TC-015682 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR53_TS6_TC6 | TC-015683 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR53_TS6_TC7 | TC-015684 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR53_TS6_TC8 | TC-015685 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR53_TS7 BUYPASS ATL105 PayPoint Check Authorization Only – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR53_TS7_TC1 | TC-015702 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only Check Type one byte over its documented maximum length (1) → declined (support to confirm) | single_rule_broken | Financial Transaction Request | not stated by the spec (FLAG) | pending_sme |
| BR53_TS7_TC2 | TC-015686 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS7_TC3 | TC-015687 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR53_TS7_TC4 | TC-015688 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR53_TS7_TC5 | TC-015689 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR53_TS7_TC6 | TC-015690 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR53_TS7_TC7 | TC-015691 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR53_TS7_TC8 | TC-015692 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR53_TS7_TC9 | TC-015693 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR53_TS8 BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR53_TS8_TC1 | TC-015694 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR53_TS8_TC2 | TC-015695 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR53_TS8_TC3 | TC-015696 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR53_TS8_TC4 | TC-015697 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR53_TS8_TC5 | TC-015698 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR53_TS8_TC6 | TC-015699 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR53_TS8_TC7 | TC-015700 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR53_TS8_TC8 | TC-015701 | BUYPASS ATL105 PayPoint Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR53_TS43 BUYPASS ATL105 PayPoint Check Authorization Only – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR53_TS43_TC1 | TC-015703 | BUYPASS ATL105 PayPoint Check SAMPLE Petroleum POS Manual / Keyed Authorization Only Prompt Code one byte over its documented maximum length (4) → declined (support to confirm) | single_rule_broken | Financial Transaction Request | not stated by the spec (FLAG) | pending_sme |

## Scenarios without test cases

- BR53_TS9 BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe
- BR53_TS10 BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe
- BR53_TS11 BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed
- BR53_TS12 BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device
- BR53_TS13 BUYPASS ATL105 PayPoint Check Authorization Only – Magnetic Stripe
- BR53_TS14 BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Magnetic Stripe
- BR53_TS15 BUYPASS ATL105 PayPoint Check Authorization Only – Manual / Keyed
- BR53_TS16 BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Mobile Commerce Device
- BR53_TS17 BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe
- BR53_TS18 BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe
- BR53_TS19 BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed
- BR53_TS20 BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device
- BR53_TS21 BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe
- BR53_TS22 BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe
- BR53_TS23 BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed
- BR53_TS24 BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device
- BR53_TS25 BUYPASS ATL105 PayPoint Check Authorization Only – Magnetic Stripe
- BR53_TS26 BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Magnetic Stripe
- BR53_TS27 BUYPASS ATL105 PayPoint Check Authorization Only – Manual / Keyed
- BR53_TS28 BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Mobile Commerce Device
- BR53_TS29 BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe
- BR53_TS30 BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe
- BR53_TS31 BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed
- BR53_TS32 BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device
- BR53_TS33 BUYPASS ATL105 PayPoint Check Authorization Only – Magnetic Stripe
- BR53_TS34 BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Magnetic Stripe
- BR53_TS35 BUYPASS ATL105 PayPoint Check Authorization Only – Manual / Keyed
- BR53_TS36 BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Mobile Commerce Device
- BR53_TS37 BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe
- BR53_TS38 BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe
- BR53_TS39 BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed
- BR53_TS40 BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device
- BR53_TS41 BUYPASS ATL105 PayPoint Check Authorization Only – Magnetic Stripe
- BR53_TS42 BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Magnetic Stripe
- BR53_TS44 BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Mobile Commerce Device
- BR53_TS45 BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe
- BR53_TS46 BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe
- BR53_TS47 BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed
- BR53_TS48 BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device
- BR53_TS49 BUYPASS ATL105 PayPoint Check Authorization Only – Magnetic Stripe
- BR53_TS50 BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Magnetic Stripe
- BR53_TS51 BUYPASS ATL105 PayPoint Check Authorization Only – Manual / Keyed
- BR53_TS52 BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Mobile Commerce Device
- BR53_TS53 BUYPASS ATL105 PayPoint Check Purchase/Capture – Magnetic Stripe
- BR53_TS54 BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Magnetic Stripe
- BR53_TS55 BUYPASS ATL105 PayPoint Check Purchase/Capture – Manual / Keyed
- BR53_TS56 BUYPASS ATL105 PayPoint Check Purchase/Capture – Contactless Mobile Commerce Device
- BR53_TS57 BUYPASS ATL105 PayPoint Check Authorization Only – Magnetic Stripe
- BR53_TS58 BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Magnetic Stripe
- BR53_TS59 BUYPASS ATL105 PayPoint Check Authorization Only – Manual / Keyed
- BR53_TS60 BUYPASS ATL105 PayPoint Check Authorization Only – Contactless Mobile Commerce Device

## Planned but not generated

- BR53_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 36 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 36 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 37 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 82 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 82 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 82 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 82 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS37 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS37 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS38 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS38 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS39 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS39 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS40 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS40 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS41 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS41 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS42 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS42 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS43 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS43 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS44 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR53_TS44 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR53_TS21 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS22 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS23 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS24 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS25 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS26 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS27 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS28 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS29 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS30 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS31 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS32 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS33 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS34 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS35 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS36 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS45 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS46 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS47 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS48 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS49 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS50 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS51 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS52 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS53 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS54 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS55 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS56 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS57 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS58 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS59 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR53_TS60 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

0 of 0 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (19)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-PAYPOINT-PURCHASE-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |

## Validation findings

- T4_required_segment: TC-015661 step 1: required Segment 123 not populated
- T3_entry_lifecycle: TC-015671 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-015672 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-015673 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-015674 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-015676 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- no_baseline: scenario TS-ATL105-CHECK-PAYPOINT-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED (BUYPASS ATL105 PayPoint Check Authorization Only – Manual / Keyed) has test cases but no positive baseline
