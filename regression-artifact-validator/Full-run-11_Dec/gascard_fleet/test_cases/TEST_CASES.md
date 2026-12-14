# Test cases - BR79 BUYPASS ATL105 Gascard Fleet

Build `full-atl105-b270b74a8a`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 88 |
| Test cases | 150 |
| By status | pending_sme: 150 |
| By polarity | Positive: 130, Negative: 20 |
| Verification | PASS: 150 |
| Verification level | PASS_WITH_ADVISORIES: 150 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 125, ASSERT: 20, INFER: 5 |
| Scenarios with test cases | 14 / 88 |
| Validation | 16 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 42 |
| decision_table Decision table | 25 |
| valid_flow Valid flow | 36 |
| running_total Running total / state | 20 |
| response_check Response / oracle check | 21 |
| single_rule_broken Single rule broken | 6 |

## BR79 BUYPASS ATL105 Gascard Fleet


### BR79_TS1 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR79_TS1_TC1 | TC-021435 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR79_TS1_TC2 | TC-021437 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR79_TS1_TC3 | TC-021438 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR79_TS1_TC4 | TC-021439 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR79_TS1_TC5 | TC-021440 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR79_TS1_TC6 | TC-021442 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR79_TS1_TC7 | TC-021443 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR79_TS1_TC8 | TC-021449 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR79_TS1_TC9 | TC-021450 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR79_TS1_TC10 | TC-021451 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR79_TS1_TC11 | TC-021452 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR79_TS1_TC12 | TC-021453 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR79_TS1_TC13 | TC-021456 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR79_TS1_TC14 | TC-021457 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | pending_sme |
| BR79_TS1_TC15 | TC-021458 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR79_TS1_TC16 | TC-021459 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR79_TS1_TC17 | TC-021460 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR79_TS1_TC18 | TC-021461 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR79_TS1_TC19 | TC-021462 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR79_TS1_TC20 | TC-021466 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR79_TS1_TC21 | TC-021468 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR79_TS1_TC22 | TC-021469 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS1_TC23 | TC-021470 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS1_TC24 | TC-021471 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME | happy_path | Z | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS1_TC25 | TC-021472 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME | happy_path | S | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS1_TC26 | TC-021473 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS1_TC27 | TC-021474 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR79_TS2 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR79_TS2_TC1 | TC-021475 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS2_TC2 | TC-021477 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS2_TC3 | TC-021478 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS2_TC4 | TC-021479 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS2_TC5 | TC-021480 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS2_TC6 | TC-021482 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS2_TC7 | TC-021483 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS2_TC8 | TC-021488 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS2_TC9 | TC-021489 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS2_TC10 | TC-021490 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS2_TC11 | TC-021491 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS2_TC12 | TC-021494 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS2_TC13 | TC-021495 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS2_TC14 | TC-021496 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS2_TC15 | TC-021497 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR79_TS2_TC16 | TC-021498 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS2_TC17 | TC-021501 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS2_TC18 | TC-021502 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS2_TC19 | TC-021504 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR79_TS3 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR79_TS3_TC1 | TC-021505 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS3_TC2 | TC-021507 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS3_TC3 | TC-021508 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS3_TC4 | TC-021509 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS3_TC5 | TC-021510 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS3_TC6 | TC-021512 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS3_TC7 | TC-021513 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS3_TC8 | TC-021519 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS3_TC9 | TC-021520 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS3_TC10 | TC-021521 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS3_TC11 | TC-021522 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS3_TC12 | TC-021525 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS3_TC13 | TC-021526 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS3_TC14 | TC-021527 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS3_TC15 | TC-021528 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS3_TC16 | TC-021529 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR79_TS3_TC17 | TC-021530 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS3_TC18 | TC-021533 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS3_TC19 | TC-021534 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS3_TC20 | TC-021536 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR79_TS4 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR79_TS4_TC1 | TC-021537 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS4_TC2 | TC-021539 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS4_TC3 | TC-021540 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS4_TC4 | TC-021541 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS4_TC5 | TC-021542 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS4_TC6 | TC-021544 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS4_TC7 | TC-021545 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS4_TC8 | TC-021550 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS4_TC9 | TC-021551 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS4_TC10 | TC-021552 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS4_TC11 | TC-021553 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS4_TC12 | TC-021556 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS4_TC13 | TC-021557 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS4_TC14 | TC-021558 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS4_TC15 | TC-021559 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS4_TC16 | TC-021560 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR79_TS4_TC17 | TC-021561 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS4_TC18 | TC-021564 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS4_TC19 | TC-021565 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS4_TC20 | TC-021567 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR79_TS5 BUYPASS ATL105 Gascard Fleet Authorization Only – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR79_TS5_TC1 | TC-021568 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR79_TS5_TC2 | TC-021569 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) | decision_table | 3 | 1: 2 (FLAG) | pending_sme |
| BR79_TS5_TC3 | TC-021570 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR79_TS5_TC4 | TC-021571 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR79_TS5_TC5 | TC-021572 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR79_TS5_TC6 | TC-021573 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR79_TS5_TC7 | TC-021574 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR79_TS5_TC8 | TC-021575 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR79_TS5_TC9 | TC-021577 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR79_TS6 BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR79_TS6_TC1 | TC-021631 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only Product Code one byte over its documented maximum length (3) → declined (support to confirm) | single_rule_broken | Financial Transaction Request | not stated by the spec (FLAG) | pending_sme |
| BR79_TS6_TC2 | TC-021579 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS6_TC3 | TC-021580 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS6_TC4 | TC-021581 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS6_TC5 | TC-021582 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR79_TS6_TC6 | TC-021583 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS6_TC7 | TC-021584 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS6_TC8 | TC-021585 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR79_TS6_TC9 | TC-021586 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS6_TC10 | TC-021587 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS6_TC11 | TC-021588 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR79_TS7 BUYPASS ATL105 Gascard Fleet Authorization Only – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR79_TS7_TC1 | TC-021589 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS7_TC2 | TC-021590 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS7_TC3 | TC-021591 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS7_TC4 | TC-021592 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR79_TS7_TC5 | TC-021593 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS7_TC6 | TC-021594 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS7_TC7 | TC-021595 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR79_TS7_TC8 | TC-021596 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS7_TC9 | TC-021598 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS7_TC10 | TC-021599 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR79_TS8 BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR79_TS8_TC1 | TC-021600 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS8_TC2 | TC-021601 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS8_TC3 | TC-021602 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS8_TC4 | TC-021603 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR79_TS8_TC5 | TC-021604 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS8_TC6 | TC-021605 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS8_TC7 | TC-021606 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR79_TS8_TC8 | TC-021607 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS8_TC9 | TC-021608 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS8_TC10 | TC-021609 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR79_TS9 BUYPASS ATL105 Gascard Fleet Merchandise Return – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR79_TS9_TC1 | TC-021632 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return Required field Account Number omitted → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR79_TS9_TC2 | TC-021635 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return Required field Terminal Identifier omitted → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR79_TS9_TC3 | TC-021610 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR79_TS9_TC4 | TC-021611 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved | valid_flow | 7 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR79_TS9_TC5 | TC-021612 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved | valid_flow | 7 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR79_TS9_TC6 | TC-021613 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR79_TS9_TC7 | TC-021615 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm) | single_rule_broken | 7 -> U | 1: 0 (ASSERT) ; 2: 1 (FLAG) | pending_sme |

### BR79_TS10 BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR79_TS10_TC1 | TC-021616 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS10_TC2 | TC-021617 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS10_TC3 | TC-021618 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS10_TC4 | TC-021619 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS10_TC5 | TC-021620 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR79_TS11 BUYPASS ATL105 Gascard Fleet Merchandise Return – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR79_TS11_TC1 | TC-021621 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS11_TC2 | TC-021622 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS11_TC3 | TC-021623 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS11_TC4 | TC-021624 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS11_TC5 | TC-021625 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR79_TS12 BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR79_TS12_TC1 | TC-021626 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR79_TS12_TC2 | TC-021627 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS12_TC3 | TC-021628 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS12_TC4 | TC-021629 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR79_TS12_TC5 | TC-021630 | BUYPASS ATL105 Gascard Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR79_TS57 BUYPASS ATL105 Gascard Fleet Authorization Only – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR79_TS57_TC1 | TC-021634 | BUYPASS ATL105 Gascard Fleet SAMPLE Petroleum POS Magnetic Stripe Authorization Only Driver/Identification Number one byte over its documented maximum length (10) → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | pending_sme |

### BR79_TS59 BUYPASS ATL105 Gascard Fleet Authorization Only – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR79_TS59_TC1 | TC-021633 | BUYPASS ATL105 Gascard Fleet SAMPLE Petroleum POS Manual / Keyed Authorization Only Sequence Number one byte over its documented maximum length (6) → declined (support to confirm) | single_rule_broken | Financial Transaction Request | not stated by the spec (FLAG) | pending_sme |

## Scenarios without test cases

- BR79_TS13 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe
- BR79_TS14 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR79_TS15 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed
- BR79_TS16 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR79_TS17 BUYPASS ATL105 Gascard Fleet Authorization Only – Magnetic Stripe
- BR79_TS18 BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Magnetic Stripe
- BR79_TS19 BUYPASS ATL105 Gascard Fleet Authorization Only – Manual / Keyed
- BR79_TS20 BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Mobile Commerce Device
- BR79_TS21 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe
- BR79_TS22 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR79_TS23 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed
- BR79_TS24 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR79_TS25 BUYPASS ATL105 Gascard Fleet Merchandise Return – Magnetic Stripe
- BR79_TS26 BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Magnetic Stripe
- BR79_TS27 BUYPASS ATL105 Gascard Fleet Merchandise Return – Manual / Keyed
- BR79_TS28 BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Mobile Commerce Device
- BR79_TS29 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe
- BR79_TS30 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR79_TS31 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed
- BR79_TS32 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR79_TS33 BUYPASS ATL105 Gascard Fleet Authorization Only – Magnetic Stripe
- BR79_TS34 BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Magnetic Stripe
- BR79_TS35 BUYPASS ATL105 Gascard Fleet Authorization Only – Manual / Keyed
- BR79_TS36 BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Mobile Commerce Device
- BR79_TS37 BUYPASS ATL105 Gascard Fleet Merchandise Return – Magnetic Stripe
- BR79_TS38 BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Magnetic Stripe
- BR79_TS39 BUYPASS ATL105 Gascard Fleet Merchandise Return – Manual / Keyed
- BR79_TS40 BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Mobile Commerce Device
- BR79_TS41 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe
- BR79_TS42 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR79_TS43 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed
- BR79_TS44 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR79_TS45 BUYPASS ATL105 Gascard Fleet Authorization Only – Magnetic Stripe
- BR79_TS46 BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Magnetic Stripe
- BR79_TS47 BUYPASS ATL105 Gascard Fleet Authorization Only – Manual / Keyed
- BR79_TS48 BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Mobile Commerce Device
- BR79_TS49 BUYPASS ATL105 Gascard Fleet Merchandise Return – Magnetic Stripe
- BR79_TS50 BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Magnetic Stripe
- BR79_TS51 BUYPASS ATL105 Gascard Fleet Merchandise Return – Manual / Keyed
- BR79_TS52 BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Mobile Commerce Device
- BR79_TS53 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe
- BR79_TS54 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR79_TS55 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed
- BR79_TS56 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR79_TS58 BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Magnetic Stripe
- BR79_TS60 BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Mobile Commerce Device
- BR79_TS61 BUYPASS ATL105 Gascard Fleet Merchandise Return – Magnetic Stripe
- BR79_TS62 BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Magnetic Stripe
- BR79_TS63 BUYPASS ATL105 Gascard Fleet Merchandise Return – Manual / Keyed
- BR79_TS64 BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Mobile Commerce Device
- BR79_TS65 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe
- BR79_TS66 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR79_TS67 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed
- BR79_TS68 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR79_TS69 BUYPASS ATL105 Gascard Fleet Authorization Only – Magnetic Stripe
- BR79_TS70 BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Magnetic Stripe
- BR79_TS71 BUYPASS ATL105 Gascard Fleet Authorization Only – Manual / Keyed
- BR79_TS72 BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Mobile Commerce Device
- BR79_TS73 BUYPASS ATL105 Gascard Fleet Merchandise Return – Magnetic Stripe
- BR79_TS74 BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Magnetic Stripe
- BR79_TS75 BUYPASS ATL105 Gascard Fleet Merchandise Return – Manual / Keyed
- BR79_TS76 BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Mobile Commerce Device
- BR79_TS77 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Magnetic Stripe
- BR79_TS78 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR79_TS79 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Manual / Keyed
- BR79_TS80 BUYPASS ATL105 Gascard Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR79_TS81 BUYPASS ATL105 Gascard Fleet Authorization Only – Magnetic Stripe
- BR79_TS82 BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Magnetic Stripe
- BR79_TS83 BUYPASS ATL105 Gascard Fleet Authorization Only – Manual / Keyed
- BR79_TS84 BUYPASS ATL105 Gascard Fleet Authorization Only – Contactless Mobile Commerce Device
- BR79_TS85 BUYPASS ATL105 Gascard Fleet Merchandise Return – Magnetic Stripe
- BR79_TS86 BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Magnetic Stripe
- BR79_TS87 BUYPASS ATL105 Gascard Fleet Merchandise Return – Manual / Keyed
- BR79_TS88 BUYPASS ATL105 Gascard Fleet Merchandise Return – Contactless Mobile Commerce Device

## Planned but not generated

- BR79_TS1 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR79_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 37 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS2 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR79_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 47 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS3 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR79_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 46 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS4 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR79_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 48 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 101 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 102 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 101 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 102 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS9 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR79_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 105 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS10 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR79_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 107 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS11 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR79_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 107 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS12 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR79_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 107 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS13 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR79_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS14 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR79_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS15 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR79_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS16 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR79_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS17 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR79_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS18 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR79_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS19 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR79_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS20 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR79_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS21 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR79_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS22 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR79_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS23 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR79_TS23 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS23 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS24 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR79_TS24 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS24 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS25 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR79_TS25 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS25 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS26 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR79_TS26 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS26 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS27 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR79_TS27 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS27 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS28 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR79_TS28 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS28 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS53 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR79_TS53 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS53 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS54 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR79_TS54 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS54 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS55 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR79_TS55 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS55 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS56 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR79_TS56 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS56 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS57 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR79_TS57 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS57 : TEMPLATE_NOT_FOR_SCENARIO: 22 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS58 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR79_TS58 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS58 : TEMPLATE_NOT_FOR_SCENARIO: 23 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS59 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR79_TS59 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS59 : TEMPLATE_NOT_FOR_SCENARIO: 22 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS60 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR79_TS60 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS60 : TEMPLATE_NOT_FOR_SCENARIO: 23 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS61 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR79_TS61 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS61 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS62 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR79_TS62 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS62 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS63 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR79_TS63 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS63 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS64 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR79_TS64 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR79_TS64 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR79_TS29 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS30 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS31 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS32 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS33 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS34 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS35 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS36 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS37 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS38 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS39 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS40 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS41 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS42 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS43 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS44 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS45 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS46 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS47 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS48 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS49 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS50 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS51 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS52 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS65 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS66 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS67 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS68 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS69 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS70 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS71 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS72 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS73 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS74 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS75 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS76 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS77 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS78 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS79 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS80 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS81 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS82 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS83 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS84 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS85 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS86 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS87 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS88 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR79_TS53 G-DT-442cafb798: RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies is disputed (an SME question)
- BR79_TS54 G-DT-442cafb798: RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies is disputed (an SME question)
- BR79_TS55 G-DT-442cafb798: RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies is disputed (an SME question)
- BR79_TS56 G-DT-442cafb798: RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies is disputed (an SME question)

## Follow-on legs (reversal / void / cancellation ...)

4 of 4 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (26)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-GASCARD-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-GASCARD-RETURN-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-GASCARD-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies |
| scenario_without_test_cases | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies |
| scenario_without_test_cases | TS-ATL105-FLEET-GASCARD-PURCHASE-MANUAL@PETROLEUM-ATTENDED | RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies |
| scenario_without_test_cases | TS-ATL105-FLEET-GASCARD-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies |
| scenario_without_test_cases | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-GASCARD-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-GASCARD-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-GASCARD-RETURN-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-GASCARD-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |

## Validation findings

- T3_entry_lifecycle: TC-021458 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-021459 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-021461 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-021556 step 1: required Segment 123 not populated
- T3_entry_lifecycle: TC-021570 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-021571 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-021571 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-021572 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-021573 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-021574 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-021577 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-021611 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-021612 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-021615 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- no_baseline: scenario TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED (BUYPASS ATL105 Gascard Fleet Authorization Only – Magnetic Stripe) has test cases but no positive baseline
- no_baseline: scenario TS-ATL105-FLEET-GASCARD-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED (BUYPASS ATL105 Gascard Fleet Authorization Only – Manual / Keyed) has test cases but no positive baseline
