# Test cases - BR12 BUYPASS ATL105 Certegy Check

Build `full-atl105-cabb3d4227`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 60 |
| Test cases | 107 |
| By status | pending_sme: 107 |
| By polarity | Positive: 92, Negative: 15 |
| Verification | PASS: 107 |
| Verification level | PASS_WITH_ADVISORIES: 107 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 88, ASSERT: 16, INFER: 3 |
| Scenarios with test cases | 9 / 60 |
| Validation | 7 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 36 |
| decision_table Decision table | 21 |
| valid_flow Valid flow | 16 |
| running_total Running total / state | 12 |
| response_check Response / oracle check | 20 |
| single_rule_broken Single rule broken | 2 |

## BR12 BUYPASS ATL105 Certegy Check


### BR12_TS1 BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR12_TS1_TC1 | TC-005312 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR12_TS1_TC2 | TC-005314 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC3 | TC-005315 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC4 | TC-005316 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC5 | TC-005318 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC6 | TC-005319 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC7 | TC-005324 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR12_TS1_TC8 | TC-005325 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR12_TS1_TC9 | TC-005326 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC10 | TC-005327 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC11 | TC-005328 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Check Data Segment sent → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC12 | TC-005329 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC13 | TC-005330 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | pending_sme |
| BR12_TS1_TC14 | TC-005331 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC15 | TC-005332 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR12_TS1_TC16 | TC-005335 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR12_TS1_TC17 | TC-005336 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC18 | TC-005338 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC19 | TC-005339 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS1_TC20 | TC-005340 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS1_TC21 | TC-005341 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → outcome awaits SME | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS1_TC22 | TC-005342 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME | happy_path | 8 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS1_TC23 | TC-005343 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Time-out Reversal (support to confirm) → outcome awaits SME | happy_path | Z | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS1_TC24 | TC-005344 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME | happy_path | S | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS1_TC25 | TC-005345 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS1_TC26 | TC-005346 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR12_TS2 BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR12_TS2_TC1 | TC-005347 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS2_TC2 | TC-005349 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS2_TC3 | TC-005350 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS2_TC4 | TC-005351 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS2_TC5 | TC-005353 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS2_TC6 | TC-005354 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS2_TC7 | TC-005359 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS2_TC8 | TC-005360 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS2_TC9 | TC-005361 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS2_TC10 | TC-005362 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Check Data Segment sent → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS2_TC11 | TC-005363 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS2_TC12 | TC-005364 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS2_TC13 | TC-005367 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS2_TC14 | TC-005368 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS2_TC15 | TC-005370 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR12_TS3 BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR12_TS3_TC1 | TC-005371 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS3_TC2 | TC-005373 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS3_TC3 | TC-005374 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS3_TC4 | TC-005375 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS3_TC5 | TC-005377 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS3_TC6 | TC-005378 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS3_TC7 | TC-005383 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS3_TC8 | TC-005384 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS3_TC9 | TC-005385 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS3_TC10 | TC-005386 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Check Data Segment sent → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS3_TC11 | TC-005387 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS3_TC12 | TC-005388 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS3_TC13 | TC-005389 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS3_TC14 | TC-005392 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS3_TC15 | TC-005393 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS3_TC16 | TC-005395 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR12_TS4 BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR12_TS4_TC1 | TC-005396 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC2 | TC-005398 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC3 | TC-005399 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC4 | TC-005400 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC5 | TC-005402 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC6 | TC-005403 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC7 | TC-005408 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC8 | TC-005409 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC9 | TC-005410 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC10 | TC-005411 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Check Data Segment sent → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC11 | TC-005412 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC12 | TC-005413 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC13 | TC-005414 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC14 | TC-005417 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC15 | TC-005418 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC16 | TC-005420 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR12_TS5 BUYPASS ATL105 Certegy Check Authorization Only – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR12_TS5_TC1 | TC-005421 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR12_TS5_TC2 | TC-005422 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR12_TS5_TC3 | TC-005423 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR12_TS5_TC4 | TC-005424 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR12_TS5_TC5 | TC-005425 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR12_TS5_TC6 | TC-005426 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR12_TS5_TC7 | TC-005427 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR12_TS5_TC8 | TC-005428 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Authorization Only (card issuer declines) → declined | response_check | 3 | 1: 1 (ASSERT) | pending_sme |

### BR12_TS6 BUYPASS ATL105 Certegy Check Authorization Only – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR12_TS6_TC1 | TC-005429 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS6_TC2 | TC-005430 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS6_TC3 | TC-005431 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS6_TC4 | TC-005432 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS6_TC5 | TC-005433 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR12_TS6_TC6 | TC-005434 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS6_TC7 | TC-005435 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS6_TC8 | TC-005436 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR12_TS7 BUYPASS ATL105 Certegy Check Authorization Only – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR12_TS7_TC1 | TC-005453 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only Check Type one byte over its documented maximum length (1) → declined (support to confirm) | single_rule_broken | Financial Transaction Request | not stated by the spec (FLAG) | pending_sme |
| BR12_TS7_TC2 | TC-005437 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS7_TC3 | TC-005438 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS7_TC4 | TC-005439 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS7_TC5 | TC-005440 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS7_TC6 | TC-005441 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR12_TS7_TC7 | TC-005442 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS7_TC8 | TC-005443 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS7_TC9 | TC-005444 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR12_TS8 BUYPASS ATL105 Certegy Check Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR12_TS8_TC1 | TC-005445 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS8_TC2 | TC-005446 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS8_TC3 | TC-005447 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS8_TC4 | TC-005448 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS8_TC5 | TC-005449 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR12_TS8_TC6 | TC-005450 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS8_TC7 | TC-005451 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS8_TC8 | TC-005452 | BUYPASS ATL105 Certegy Check MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR12_TS43 BUYPASS ATL105 Certegy Check Authorization Only – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR12_TS43_TC1 | TC-005454 | BUYPASS ATL105 Certegy Check SAMPLE Petroleum POS Manual / Keyed Authorization Only Prompt Code one byte over its documented maximum length (4) → declined (support to confirm) | single_rule_broken | Financial Transaction Request | not stated by the spec (FLAG) | pending_sme |

## Scenarios without test cases

- BR12_TS9 BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe
- BR12_TS10 BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe
- BR12_TS11 BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed
- BR12_TS12 BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device
- BR12_TS13 BUYPASS ATL105 Certegy Check Authorization Only – Magnetic Stripe
- BR12_TS14 BUYPASS ATL105 Certegy Check Authorization Only – Contactless Magnetic Stripe
- BR12_TS15 BUYPASS ATL105 Certegy Check Authorization Only – Manual / Keyed
- BR12_TS16 BUYPASS ATL105 Certegy Check Authorization Only – Contactless Mobile Commerce Device
- BR12_TS17 BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe
- BR12_TS18 BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe
- BR12_TS19 BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed
- BR12_TS20 BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device
- BR12_TS21 BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe
- BR12_TS22 BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe
- BR12_TS23 BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed
- BR12_TS24 BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device
- BR12_TS25 BUYPASS ATL105 Certegy Check Authorization Only – Magnetic Stripe
- BR12_TS26 BUYPASS ATL105 Certegy Check Authorization Only – Contactless Magnetic Stripe
- BR12_TS27 BUYPASS ATL105 Certegy Check Authorization Only – Manual / Keyed
- BR12_TS28 BUYPASS ATL105 Certegy Check Authorization Only – Contactless Mobile Commerce Device
- BR12_TS29 BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe
- BR12_TS30 BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe
- BR12_TS31 BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed
- BR12_TS32 BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device
- BR12_TS33 BUYPASS ATL105 Certegy Check Authorization Only – Magnetic Stripe
- BR12_TS34 BUYPASS ATL105 Certegy Check Authorization Only – Contactless Magnetic Stripe
- BR12_TS35 BUYPASS ATL105 Certegy Check Authorization Only – Manual / Keyed
- BR12_TS36 BUYPASS ATL105 Certegy Check Authorization Only – Contactless Mobile Commerce Device
- BR12_TS37 BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe
- BR12_TS38 BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe
- BR12_TS39 BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed
- BR12_TS40 BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device
- BR12_TS41 BUYPASS ATL105 Certegy Check Authorization Only – Magnetic Stripe
- BR12_TS42 BUYPASS ATL105 Certegy Check Authorization Only – Contactless Magnetic Stripe
- BR12_TS44 BUYPASS ATL105 Certegy Check Authorization Only – Contactless Mobile Commerce Device
- BR12_TS45 BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe
- BR12_TS46 BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe
- BR12_TS47 BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed
- BR12_TS48 BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device
- BR12_TS49 BUYPASS ATL105 Certegy Check Authorization Only – Magnetic Stripe
- BR12_TS50 BUYPASS ATL105 Certegy Check Authorization Only – Contactless Magnetic Stripe
- BR12_TS51 BUYPASS ATL105 Certegy Check Authorization Only – Manual / Keyed
- BR12_TS52 BUYPASS ATL105 Certegy Check Authorization Only – Contactless Mobile Commerce Device
- BR12_TS53 BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe
- BR12_TS54 BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe
- BR12_TS55 BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed
- BR12_TS56 BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device
- BR12_TS57 BUYPASS ATL105 Certegy Check Authorization Only – Magnetic Stripe
- BR12_TS58 BUYPASS ATL105 Certegy Check Authorization Only – Contactless Magnetic Stripe
- BR12_TS59 BUYPASS ATL105 Certegy Check Authorization Only – Manual / Keyed
- BR12_TS60 BUYPASS ATL105 Certegy Check Authorization Only – Contactless Mobile Commerce Device

## Planned but not generated

- BR12_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 36 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 36 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 37 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 82 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 82 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 82 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 82 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS37 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS37 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS38 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS38 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS39 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS39 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS40 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS40 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS41 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS41 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS42 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS42 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS43 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS43 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS44 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS44 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS21 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS22 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS23 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS24 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS25 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS26 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS27 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS28 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS29 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS30 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS31 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS32 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS33 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS34 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS35 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS36 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS45 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS46 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS47 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS48 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS49 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS50 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS51 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS52 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS53 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS54 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS55 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS56 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS57 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS58 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS59 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS60 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

0 of 0 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (19)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |

## Validation findings

- T4_required_segment: TC-005412 step 1: required Segment 123 not populated
- T3_entry_lifecycle: TC-005422 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005423 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005424 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005425 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-005427 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- no_baseline: scenario TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED (BUYPASS ATL105 Certegy Check Authorization Only – Manual / Keyed) has test cases but no positive baseline
