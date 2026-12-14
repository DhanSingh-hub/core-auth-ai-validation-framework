# Test cases - BR13 BUYPASS ATL105 ECA/ TeleCheck Service Check

Build `full-atl105-58fd38e3a8`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 60 |
| Test cases | 106 |
| By status | pending_sme: 106 |
| By polarity | Positive: 91, Negative: 15 |
| Verification | PASS: 106 |
| Verification level | PASS_WITH_ADVISORIES: 106 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 88, ASSERT: 15, INFER: 3 |
| Scenarios with test cases | 9 / 60 |
| Validation | 6 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 36 |
| decision_table Decision table | 20 |
| valid_flow Valid flow | 16 |
| running_total Running total / state | 12 |
| response_check Response / oracle check | 18 |
| single_rule_broken Single rule broken | 4 |

## BR13 BUYPASS ATL105 ECA/ TeleCheck Service Check


### BR13_TS1 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR13_TS1_TC1 | TC-005455 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR13_TS1_TC2 | TC-005457 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR13_TS1_TC3 | TC-005458 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR13_TS1_TC4 | TC-005459 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR13_TS1_TC5 | TC-005461 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR13_TS1_TC6 | TC-005462 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR13_TS1_TC7 | TC-005467 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR13_TS1_TC8 | TC-005468 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR13_TS1_TC9 | TC-005469 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR13_TS1_TC10 | TC-005470 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR13_TS1_TC11 | TC-005473 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional Check Data Segment → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR13_TS1_TC12 | TC-005474 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR13_TS1_TC13 | TC-005475 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | pending_sme |
| BR13_TS1_TC14 | TC-005476 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR13_TS1_TC15 | TC-005477 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR13_TS1_TC16 | TC-005481 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR13_TS1_TC17 | TC-005483 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR13_TS1_TC18 | TC-005484 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS1_TC19 | TC-005485 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS1_TC20 | TC-005486 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → outcome awaits SME | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS1_TC21 | TC-005487 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME | happy_path | 8 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS1_TC22 | TC-005488 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME | happy_path | Z | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS1_TC23 | TC-005489 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME | happy_path | S | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS1_TC24 | TC-005490 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS1_TC25 | TC-005491 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR13_TS2 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR13_TS2_TC1 | TC-005604 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture Required field Account Number omitted → declined (support to confirm) | single_rule_broken | ECA/TeleCheck Service Transaction Request | not stated by the spec (FLAG) | pending_sme |
| BR13_TS2_TC2 | TC-005492 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS2_TC3 | TC-005494 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS2_TC4 | TC-005495 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS2_TC5 | TC-005496 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS2_TC6 | TC-005498 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS2_TC7 | TC-005499 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS2_TC8 | TC-005504 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS2_TC9 | TC-005505 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS2_TC10 | TC-005506 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS2_TC11 | TC-005509 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional Check Data Segment → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS2_TC12 | TC-005510 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR13_TS2_TC13 | TC-005511 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR13_TS2_TC14 | TC-005514 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS2_TC15 | TC-005515 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS2_TC16 | TC-005517 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR13_TS3 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR13_TS3_TC1 | TC-005518 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS3_TC2 | TC-005520 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS3_TC3 | TC-005521 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS3_TC4 | TC-005522 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS3_TC5 | TC-005524 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS3_TC6 | TC-005525 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS3_TC7 | TC-005530 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS3_TC8 | TC-005531 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS3_TC9 | TC-005532 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS3_TC10 | TC-005535 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional Check Data Segment → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS3_TC11 | TC-005536 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS3_TC12 | TC-005537 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR13_TS3_TC13 | TC-005538 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR13_TS3_TC14 | TC-005541 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS3_TC15 | TC-005542 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS3_TC16 | TC-005544 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR13_TS4 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR13_TS4_TC1 | TC-005545 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS4_TC2 | TC-005547 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS4_TC3 | TC-005548 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS4_TC4 | TC-005549 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS4_TC5 | TC-005551 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS4_TC6 | TC-005552 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS4_TC7 | TC-005557 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS4_TC8 | TC-005558 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS4_TC9 | TC-005559 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS4_TC10 | TC-005562 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional Check Data Segment → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS4_TC11 | TC-005563 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR13_TS4_TC12 | TC-005564 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR13_TS4_TC13 | TC-005567 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS4_TC14 | TC-005568 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS4_TC15 | TC-005570 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR13_TS5 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR13_TS5_TC1 | TC-005571 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR13_TS5_TC2 | TC-005572 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR13_TS5_TC3 | TC-005573 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR13_TS5_TC4 | TC-005574 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR13_TS5_TC5 | TC-005575 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR13_TS5_TC6 | TC-005576 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR13_TS5_TC7 | TC-005577 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR13_TS6 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR13_TS6_TC1 | TC-005579 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS6_TC2 | TC-005580 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR13_TS6_TC3 | TC-005581 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR13_TS6_TC4 | TC-005582 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR13_TS6_TC5 | TC-005583 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR13_TS6_TC6 | TC-005584 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR13_TS6_TC7 | TC-005585 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR13_TS6_TC8 | TC-005586 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR13_TS7 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR13_TS7_TC1 | TC-005603 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only Check Type one byte over its documented maximum length (1) → declined (support to confirm) | single_rule_broken | ECA/TeleCheck Service Transaction Request | not stated by the spec (FLAG) | pending_sme |
| BR13_TS7_TC2 | TC-005587 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS7_TC3 | TC-005588 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR13_TS7_TC4 | TC-005589 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR13_TS7_TC5 | TC-005590 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR13_TS7_TC6 | TC-005591 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR13_TS7_TC7 | TC-005592 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR13_TS7_TC8 | TC-005593 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR13_TS7_TC9 | TC-005594 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR13_TS8 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR13_TS8_TC1 | TC-005606 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only Required field Terminal Identifier omitted → declined (support to confirm) | single_rule_broken | ECA/TeleCheck Service Transaction Request | not stated by the spec (FLAG) | pending_sme |
| BR13_TS8_TC2 | TC-005595 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR13_TS8_TC3 | TC-005596 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR13_TS8_TC4 | TC-005597 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR13_TS8_TC5 | TC-005598 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR13_TS8_TC6 | TC-005599 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR13_TS8_TC7 | TC-005600 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR13_TS8_TC8 | TC-005601 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR13_TS8_TC9 | TC-005602 | BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR13_TS43 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR13_TS43_TC1 | TC-005605 | BUYPASS ATL105 ECA/ TeleCheck Service Check SAMPLE Petroleum POS Manual / Keyed Authorization Only Prompt Code one byte over its documented maximum length (4) → declined (support to confirm) | single_rule_broken | ECA/TeleCheck Service Transaction Request | not stated by the spec (FLAG) | pending_sme |

## Scenarios without test cases

- BR13_TS9 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe
- BR13_TS10 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe
- BR13_TS11 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed
- BR13_TS12 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device
- BR13_TS13 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe
- BR13_TS14 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe
- BR13_TS15 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed
- BR13_TS16 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device
- BR13_TS17 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe
- BR13_TS18 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe
- BR13_TS19 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed
- BR13_TS20 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device
- BR13_TS21 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe
- BR13_TS22 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe
- BR13_TS23 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed
- BR13_TS24 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device
- BR13_TS25 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe
- BR13_TS26 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe
- BR13_TS27 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed
- BR13_TS28 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device
- BR13_TS29 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe
- BR13_TS30 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe
- BR13_TS31 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed
- BR13_TS32 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device
- BR13_TS33 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe
- BR13_TS34 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe
- BR13_TS35 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed
- BR13_TS36 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device
- BR13_TS37 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe
- BR13_TS38 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe
- BR13_TS39 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed
- BR13_TS40 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device
- BR13_TS41 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe
- BR13_TS42 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe
- BR13_TS44 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device
- BR13_TS45 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe
- BR13_TS46 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe
- BR13_TS47 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed
- BR13_TS48 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device
- BR13_TS49 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe
- BR13_TS50 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe
- BR13_TS51 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed
- BR13_TS52 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device
- BR13_TS53 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe
- BR13_TS54 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe
- BR13_TS55 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed
- BR13_TS56 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device
- BR13_TS57 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe
- BR13_TS58 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe
- BR13_TS59 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed
- BR13_TS60 BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device

## Planned but not generated

- BR13_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 29 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 42 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 42 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 43 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 93 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 93 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 93 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 93 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS37 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS37 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS38 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS38 : TEMPLATE_NOT_FOR_SCENARIO: 6 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS39 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS39 : TEMPLATE_NOT_FOR_SCENARIO: 6 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS40 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS40 : TEMPLATE_NOT_FOR_SCENARIO: 6 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS41 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS41 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS42 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS42 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS43 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS43 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS44 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR13_TS44 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR13_TS21 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS22 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS23 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS24 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS25 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS26 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS27 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS28 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS29 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS30 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS31 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS32 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS33 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS34 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS35 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS36 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS45 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS46 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS47 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS48 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS49 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS50 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS51 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS52 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS53 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS54 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS55 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS56 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS57 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS58 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS59 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS60 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR13_TS1 G-DT-e1edb5fdbd: RULE_PLACEMENT: BR-133-4 (undecided): missing or unclear placement: channel; BR-133-5 (undecided): missing or unclear placement: channel
- BR13_TS2 G-DT-e1edb5fdbd: RULE_PLACEMENT: BR-133-4 (undecided): missing or unclear placement: channel; BR-133-5 (undecided): missing or unclear placement: channel
- BR13_TS3 G-DT-e1edb5fdbd: RULE_PLACEMENT: BR-133-4 (undecided): missing or unclear placement: channel; BR-133-5 (undecided): missing or unclear placement: channel
- BR13_TS4 G-DT-e1edb5fdbd: RULE_PLACEMENT: BR-133-4 (undecided): missing or unclear placement: channel; BR-133-5 (undecided): missing or unclear placement: channel

## Follow-on legs (reversal / void / cancellation ...)

0 of 0 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (19)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |

## Validation findings

- T3_entry_lifecycle: TC-005572 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005573 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005574 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005575 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005577 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- no_baseline: scenario TS-ATL105-CHECK-ECA_TELECHECK_SERVICE-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED (BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed) has test cases but no positive baseline
