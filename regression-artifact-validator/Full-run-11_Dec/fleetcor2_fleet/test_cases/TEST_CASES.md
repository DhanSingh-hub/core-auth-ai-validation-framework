# Test cases - BR16 BUYPASS ATL105 Fleetcor2 Fleet

Build `full-atl105-abad1aef59`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 88 |
| Test cases | 162 |
| By status | pending_sme: 162 |
| By polarity | Positive: 142, Negative: 20 |
| Verification | PASS: 162 |
| Verification level | PASS_WITH_ADVISORIES: 162 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 137, ASSERT: 20, INFER: 5 |
| Scenarios with test cases | 14 / 88 |
| Validation | 16 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 54 |
| decision_table Decision table | 25 |
| valid_flow Valid flow | 36 |
| running_total Running total / state | 20 |
| response_check Response / oracle check | 21 |
| single_rule_broken Single rule broken | 6 |

## BR16 BUYPASS ATL105 Fleetcor2 Fleet


### BR16_TS1 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR16_TS1_TC1 | TC-006341 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR16_TS1_TC2 | TC-006342 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083] | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR16_TS1_TC3 | TC-006344 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR16_TS1_TC4 | TC-006345 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR16_TS1_TC5 | TC-006346 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR16_TS1_TC6 | TC-006347 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR16_TS1_TC7 | TC-006349 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR16_TS1_TC8 | TC-006350 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR16_TS1_TC9 | TC-006356 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR16_TS1_TC10 | TC-006357 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR16_TS1_TC11 | TC-006358 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR16_TS1_TC12 | TC-006359 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR16_TS1_TC13 | TC-006360 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR16_TS1_TC14 | TC-006363 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR16_TS1_TC15 | TC-006364 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | pending_sme |
| BR16_TS1_TC16 | TC-006365 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR16_TS1_TC17 | TC-006366 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR16_TS1_TC18 | TC-006367 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR16_TS1_TC19 | TC-006368 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR16_TS1_TC20 | TC-006369 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR16_TS1_TC21 | TC-006373 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR16_TS1_TC22 | TC-006375 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR16_TS1_TC23 | TC-006376 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS1_TC24 | TC-006377 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS1_TC25 | TC-006378 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME | happy_path | Z | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS1_TC26 | TC-006379 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME | happy_path | S | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS1_TC27 | TC-006380 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS1_TC28 | TC-006381 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR16_TS2 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR16_TS2_TC1 | TC-006382 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS2_TC2 | TC-006383 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS2_TC3 | TC-006385 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS2_TC4 | TC-006386 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS2_TC5 | TC-006387 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS2_TC6 | TC-006388 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS2_TC7 | TC-006390 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS2_TC8 | TC-006391 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS2_TC9 | TC-006396 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS2_TC10 | TC-006397 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS2_TC11 | TC-006398 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS2_TC12 | TC-006399 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS2_TC13 | TC-006402 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS2_TC14 | TC-006403 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS2_TC15 | TC-006404 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS2_TC16 | TC-006405 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR16_TS2_TC17 | TC-006406 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS2_TC18 | TC-006409 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS2_TC19 | TC-006410 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS2_TC20 | TC-006412 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR16_TS3 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR16_TS3_TC1 | TC-006413 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS3_TC2 | TC-006414 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS3_TC3 | TC-006416 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS3_TC4 | TC-006417 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS3_TC5 | TC-006418 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS3_TC6 | TC-006419 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS3_TC7 | TC-006421 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS3_TC8 | TC-006422 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS3_TC9 | TC-006428 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS3_TC10 | TC-006429 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS3_TC11 | TC-006430 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS3_TC12 | TC-006431 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS3_TC13 | TC-006434 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS3_TC14 | TC-006435 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS3_TC15 | TC-006436 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS3_TC16 | TC-006437 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS3_TC17 | TC-006438 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR16_TS3_TC18 | TC-006439 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS3_TC19 | TC-006442 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS3_TC20 | TC-006443 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS3_TC21 | TC-006445 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR16_TS4 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR16_TS4_TC1 | TC-006446 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS4_TC2 | TC-006447 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 083] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS4_TC3 | TC-006449 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS4_TC4 | TC-006450 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS4_TC5 | TC-006451 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS4_TC6 | TC-006452 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS4_TC7 | TC-006454 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS4_TC8 | TC-006455 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS4_TC9 | TC-006460 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS4_TC10 | TC-006461 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS4_TC11 | TC-006462 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS4_TC12 | TC-006463 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fleet Data Segment sent → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS4_TC13 | TC-006466 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS4_TC14 | TC-006467 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS4_TC15 | TC-006468 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS4_TC16 | TC-006469 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS4_TC17 | TC-006470 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR16_TS4_TC18 | TC-006471 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS4_TC19 | TC-006474 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS4_TC20 | TC-006475 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS4_TC21 | TC-006477 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR16_TS5 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR16_TS5_TC1 | TC-006478 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR16_TS5_TC2 | TC-006479 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083] | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR16_TS5_TC3 | TC-006480 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) | decision_table | 3 | 1: 2 (FLAG) | pending_sme |
| BR16_TS5_TC4 | TC-006481 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR16_TS5_TC5 | TC-006482 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR16_TS5_TC6 | TC-006483 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR16_TS5_TC7 | TC-006484 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR16_TS5_TC8 | TC-006485 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR16_TS5_TC9 | TC-006486 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR16_TS5_TC10 | TC-006488 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR16_TS6 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR16_TS6_TC1 | TC-006549 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only Product Code one byte over its documented maximum length (3) → declined (support to confirm) | single_rule_broken | Financial Transaction Request | not stated by the spec (FLAG) | pending_sme |
| BR16_TS6_TC2 | TC-006490 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS6_TC3 | TC-006491 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 083] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS6_TC4 | TC-006492 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS6_TC5 | TC-006493 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS6_TC6 | TC-006494 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR16_TS6_TC7 | TC-006495 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS6_TC8 | TC-006496 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS6_TC9 | TC-006497 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR16_TS6_TC10 | TC-006498 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS6_TC11 | TC-006499 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS6_TC12 | TC-006500 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR16_TS7 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR16_TS7_TC1 | TC-006501 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS7_TC2 | TC-006502 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) [Card Type 083] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS7_TC3 | TC-006503 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS7_TC4 | TC-006504 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS7_TC5 | TC-006505 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR16_TS7_TC6 | TC-006506 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS7_TC7 | TC-006507 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS7_TC8 | TC-006508 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR16_TS7_TC9 | TC-006509 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS7_TC10 | TC-006511 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS7_TC11 | TC-006512 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR16_TS8 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR16_TS8_TC1 | TC-006513 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS8_TC2 | TC-006514 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 083] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS8_TC3 | TC-006515 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Fleet Data Segment sent → approved (to confirm) (support to confirm) | decision_table | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS8_TC4 | TC-006516 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS8_TC5 | TC-006517 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR16_TS8_TC6 | TC-006518 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS8_TC7 | TC-006519 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS8_TC8 | TC-006520 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR16_TS8_TC9 | TC-006521 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS8_TC10 | TC-006522 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS8_TC11 | TC-006523 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR16_TS9 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR16_TS9_TC1 | TC-006550 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return Required field Account Number omitted → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR16_TS9_TC2 | TC-006553 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return Required field Terminal Identifier omitted → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR16_TS9_TC3 | TC-006524 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR16_TS9_TC4 | TC-006525 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083] | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR16_TS9_TC5 | TC-006526 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved | valid_flow | 7 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR16_TS9_TC6 | TC-006527 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved | valid_flow | 7 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR16_TS9_TC7 | TC-006528 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR16_TS9_TC8 | TC-006530 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm) | single_rule_broken | 7 -> U | 1: 0 (ASSERT) ; 2: 1 (FLAG) | pending_sme |

### BR16_TS10 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR16_TS10_TC1 | TC-006531 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS10_TC2 | TC-006532 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS10_TC3 | TC-006533 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS10_TC4 | TC-006534 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS10_TC5 | TC-006535 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS10_TC6 | TC-006536 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR16_TS11 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR16_TS11_TC1 | TC-006537 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS11_TC2 | TC-006538 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS11_TC3 | TC-006539 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS11_TC4 | TC-006540 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS11_TC5 | TC-006541 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS11_TC6 | TC-006542 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR16_TS12 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR16_TS12_TC1 | TC-006543 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS12_TC2 | TC-006544 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 083] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR16_TS12_TC3 | TC-006545 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS12_TC4 | TC-006546 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Purchase Reversal (authored flow FLOW-RETURN-VOID) → approved (support to confirm) | valid_flow | 7 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS12_TC5 | TC-006547 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR16_TS12_TC6 | TC-006548 | BUYPASS ATL105 Fleetcor2 Fleet MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR16_TS57 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR16_TS57_TC1 | TC-006552 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Magnetic Stripe Authorization Only Driver/Identification Number one byte over its documented maximum length (10) → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | pending_sme |

### BR16_TS59 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR16_TS59_TC1 | TC-006551 | BUYPASS ATL105 Fleetcor2 Fleet SAMPLE Petroleum POS Manual / Keyed Authorization Only Sequence Number one byte over its documented maximum length (6) → declined (support to confirm) | single_rule_broken | Financial Transaction Request | not stated by the spec (FLAG) | pending_sme |

## Scenarios without test cases

- BR16_TS13 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe
- BR16_TS14 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR16_TS15 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed
- BR16_TS16 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR16_TS17 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Magnetic Stripe
- BR16_TS18 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Magnetic Stripe
- BR16_TS19 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed
- BR16_TS20 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Mobile Commerce Device
- BR16_TS21 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe
- BR16_TS22 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR16_TS23 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed
- BR16_TS24 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR16_TS25 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Magnetic Stripe
- BR16_TS26 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Magnetic Stripe
- BR16_TS27 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Manual / Keyed
- BR16_TS28 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Mobile Commerce Device
- BR16_TS29 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe
- BR16_TS30 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR16_TS31 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed
- BR16_TS32 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR16_TS33 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Magnetic Stripe
- BR16_TS34 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Magnetic Stripe
- BR16_TS35 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed
- BR16_TS36 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Mobile Commerce Device
- BR16_TS37 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Magnetic Stripe
- BR16_TS38 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Magnetic Stripe
- BR16_TS39 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Manual / Keyed
- BR16_TS40 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Mobile Commerce Device
- BR16_TS41 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe
- BR16_TS42 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR16_TS43 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed
- BR16_TS44 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR16_TS45 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Magnetic Stripe
- BR16_TS46 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Magnetic Stripe
- BR16_TS47 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed
- BR16_TS48 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Mobile Commerce Device
- BR16_TS49 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Magnetic Stripe
- BR16_TS50 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Magnetic Stripe
- BR16_TS51 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Manual / Keyed
- BR16_TS52 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Mobile Commerce Device
- BR16_TS53 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe
- BR16_TS54 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR16_TS55 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed
- BR16_TS56 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR16_TS58 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Magnetic Stripe
- BR16_TS60 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Mobile Commerce Device
- BR16_TS61 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Magnetic Stripe
- BR16_TS62 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Magnetic Stripe
- BR16_TS63 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Manual / Keyed
- BR16_TS64 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Mobile Commerce Device
- BR16_TS65 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe
- BR16_TS66 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR16_TS67 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed
- BR16_TS68 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR16_TS69 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Magnetic Stripe
- BR16_TS70 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Magnetic Stripe
- BR16_TS71 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed
- BR16_TS72 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Mobile Commerce Device
- BR16_TS73 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Magnetic Stripe
- BR16_TS74 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Magnetic Stripe
- BR16_TS75 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Manual / Keyed
- BR16_TS76 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Mobile Commerce Device
- BR16_TS77 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Magnetic Stripe
- BR16_TS78 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Magnetic Stripe
- BR16_TS79 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Manual / Keyed
- BR16_TS80 BUYPASS ATL105 Fleetcor2 Fleet Purchase/Capture – Contactless Mobile Commerce Device
- BR16_TS81 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Magnetic Stripe
- BR16_TS82 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Magnetic Stripe
- BR16_TS83 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed
- BR16_TS84 BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Contactless Mobile Commerce Device
- BR16_TS85 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Magnetic Stripe
- BR16_TS86 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Magnetic Stripe
- BR16_TS87 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Manual / Keyed
- BR16_TS88 BUYPASS ATL105 Fleetcor2 Fleet Merchandise Return – Contactless Mobile Commerce Device

## Planned but not generated

- BR16_TS1 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR16_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 37 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS2 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR16_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 47 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS3 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR16_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 46 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS4 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR16_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 48 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 101 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 102 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 101 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 102 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS9 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR16_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 105 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS10 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR16_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 107 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS11 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR16_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 107 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS12 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR16_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 107 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS13 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR16_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS14 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR16_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS15 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR16_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS16 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR16_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS17 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR16_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS18 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR16_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS19 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR16_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS20 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR16_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS21 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR16_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS22 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR16_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS23 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR16_TS23 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS23 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS24 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR16_TS24 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS24 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS25 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR16_TS25 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS25 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS26 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR16_TS26 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS26 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS27 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR16_TS27 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS27 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS28 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR16_TS28 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS28 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS53 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR16_TS53 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS53 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS54 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR16_TS54 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS54 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS55 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR16_TS55 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS55 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS56 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR16_TS56 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS56 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS57 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR16_TS57 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS57 : TEMPLATE_NOT_FOR_SCENARIO: 22 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS58 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR16_TS58 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS58 : TEMPLATE_NOT_FOR_SCENARIO: 23 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS59 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR16_TS59 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS59 : TEMPLATE_NOT_FOR_SCENARIO: 22 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS60 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR16_TS60 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS60 : TEMPLATE_NOT_FOR_SCENARIO: 23 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS61 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR16_TS61 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS61 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS62 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR16_TS62 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS62 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS63 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR16_TS63 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS63 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS64 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR16_TS64 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR16_TS64 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR16_TS29 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS30 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS31 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS32 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS33 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS34 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS35 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS36 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS37 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS38 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS39 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS40 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS41 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS42 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS43 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS44 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS45 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS46 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS47 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS48 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS49 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS50 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS51 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS52 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS65 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS66 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS67 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS68 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS69 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS70 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS71 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS72 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS73 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS74 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS75 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS76 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS77 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS78 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS79 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS80 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS81 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS82 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS83 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS84 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS85 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS86 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS87 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS88 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR16_TS53 G-DT-442cafb798: RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies is disputed (an SME question)
- BR16_TS54 G-DT-442cafb798: RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies is disputed (an SME question)
- BR16_TS55 G-DT-442cafb798: RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies is disputed (an SME question)
- BR16_TS56 G-DT-442cafb798: RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies is disputed (an SME question)

## Follow-on legs (reversal / void / cancellation ...)

4 of 4 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (26)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-FLEETCOR2-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-FLEETCOR2-RETURN-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies |
| scenario_without_test_cases | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies |
| scenario_without_test_cases | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-MANUAL@PETROLEUM-ATTENDED | RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies |
| scenario_without_test_cases | TS-ATL105-FLEET-FLEETCOR2-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | RULE_PLACEMENT: BR-BUYPASS-PIPS-95-12 (undecided): spec judge placement is party_only: the independent answers agree on the obligated party, host enforcement and stated outcome; where the rule applies |
| scenario_without_test_cases | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-FLEETCOR2-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-FLEETCOR2-RETURN-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-FLEET-FLEETCOR2-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |

## Validation findings

- T3_entry_lifecycle: TC-006365 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006366 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006368 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-006466 step 1: required Segment 123 not populated
- T3_entry_lifecycle: TC-006481 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006482 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006482 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006483 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006484 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006485 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006488 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006526 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006527 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-006530 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- no_baseline: scenario TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED (BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Magnetic Stripe) has test cases but no positive baseline
- no_baseline: scenario TS-ATL105-FLEET-FLEETCOR2-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED (BUYPASS ATL105 Fleetcor2 Fleet Authorization Only – Manual / Keyed) has test cases but no positive baseline
