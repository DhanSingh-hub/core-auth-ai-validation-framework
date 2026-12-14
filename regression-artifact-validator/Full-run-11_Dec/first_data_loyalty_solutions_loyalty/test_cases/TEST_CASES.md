# Test cases - BR33 BUYPASS ATL105 First Data Loyalty solutions Loyalty

Build `full-atl105-2f73776bbb`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 52 |
| Test cases | 84 |
| By status | pending_sme: 84 |
| By polarity | Positive: 77, Negative: 7 |
| Verification | PASS: 84 |
| Verification level | PASS: 72, PASS_WITH_ADVISORIES: 12 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 71, ASSERT: 10, INFER: 3 |
| Scenarios with test cases | 8 / 52 |
| Validation | passed |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 15 |
| decision_table Decision table | 14 |
| valid_flow Valid flow | 20 |
| fault_recovery Fault / recovery | 8 |
| idempotency_retry Idempotency / duplicate / retry | 4 |
| running_total Running total / state | 16 |
| response_check Response / oracle check | 7 |

## BR33 BUYPASS ATL105 First Data Loyalty solutions Loyalty


### BR33_TS1 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR33_TS1_TC1 | TC-011362 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR33_TS1_TC2 | TC-011374 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR33_TS1_TC3 | TC-011375 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR33_TS1_TC4 | TC-011378 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional Loyalty Card Data Segment → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR33_TS1_TC5 | TC-011379 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR33_TS1_TC6 | TC-011381 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR33_TS1_TC7 | TC-011382 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR33_TS1_TC8 | TC-011383 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR33_TS1_TC9 | TC-011384 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR33_TS1_TC10 | TC-011385 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR33_TS1_TC11 | TC-011386 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR33_TS1_TC12 | TC-011387 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR33_TS1_TC13 | TC-011388 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR33_TS1_TC14 | TC-011389 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR33_TS1_TC15 | TC-011390 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR33_TS1_TC16 | TC-011391 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR33_TS1_TC17 | TC-011396 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR33_TS1_TC18 | TC-011397 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR33_TS1_TC19 | TC-011398 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR33_TS1_TC20 | TC-011399 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → outcome awaits SME | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR33_TS1_TC21 | TC-011400 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME | happy_path | S | 1: not stated by the spec (FLAG) | pending_sme |
| BR33_TS1_TC22 | TC-011401 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR33_TS1_TC23 | TC-011402 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR33_TS2 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR33_TS2_TC1 | TC-011403 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR33_TS2_TC2 | TC-011414 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR33_TS2_TC3 | TC-011415 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR33_TS2_TC4 | TC-011418 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional Loyalty Card Data Segment → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR33_TS2_TC5 | TC-011419 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR33_TS2_TC6 | TC-011420 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR33_TS2_TC7 | TC-011421 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR33_TS2_TC8 | TC-011422 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR33_TS2_TC9 | TC-011423 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR33_TS2_TC10 | TC-011424 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR33_TS2_TC11 | TC-011425 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR33_TS2_TC12 | TC-011426 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR33_TS2_TC13 | TC-011427 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR33_TS2_TC14 | TC-011428 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR33_TS2_TC15 | TC-011429 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR33_TS2_TC16 | TC-011432 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR33_TS3 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR33_TS3_TC1 | TC-011434 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR33_TS3_TC2 | TC-011445 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR33_TS3_TC3 | TC-011446 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR33_TS3_TC4 | TC-011449 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional Loyalty Card Data Segment → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR33_TS3_TC5 | TC-011450 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR33_TS3_TC6 | TC-011451 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR33_TS3_TC7 | TC-011452 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR33_TS3_TC8 | TC-011453 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR33_TS3_TC9 | TC-011454 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR33_TS3_TC10 | TC-011455 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR33_TS3_TC11 | TC-011456 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR33_TS3_TC12 | TC-011457 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR33_TS3_TC13 | TC-011458 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR33_TS3_TC14 | TC-011459 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR33_TS3_TC15 | TC-011460 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR33_TS3_TC16 | TC-011461 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR33_TS3_TC17 | TC-011464 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR33_TS4 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR33_TS4_TC1 | TC-011466 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR33_TS4_TC2 | TC-011477 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR33_TS4_TC3 | TC-011478 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR33_TS4_TC4 | TC-011481 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional Loyalty Card Data Segment → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR33_TS4_TC5 | TC-011482 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR33_TS4_TC6 | TC-011483 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR33_TS4_TC7 | TC-011484 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR33_TS4_TC8 | TC-011485 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR33_TS4_TC9 | TC-011486 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR33_TS4_TC10 | TC-011487 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR33_TS4_TC11 | TC-011488 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR33_TS4_TC12 | TC-011489 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR33_TS4_TC13 | TC-011490 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR33_TS4_TC14 | TC-011491 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR33_TS4_TC15 | TC-011492 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR33_TS4_TC16 | TC-011495 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR33_TS5 BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR33_TS5_TC1 | TC-011497 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Loyalty Advice Function → approved (support to confirm) | happy_path | V | 1: not stated by the spec (FLAG) | pending_sme |
| BR33_TS5_TC2 | TC-011498 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Loyalty Advice Function, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | V -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR33_TS5_TC3 | TC-011499 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Loyalty Advice Function (card issuer declines) → declined (to confirm) (support to confirm) | response_check | V | 1: not stated by the spec (FLAG) | pending_sme |

### BR33_TS6 BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR33_TS6_TC1 | TC-011500 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Loyalty Advice Function → approved (support to confirm) | happy_path | V | 1: not stated by the spec (FLAG) | pending_sme |
| BR33_TS6_TC2 | TC-011501 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Loyalty Advice Function, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | V -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR33_TS6_TC3 | TC-011502 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Magnetic Stripe Loyalty Advice Function (card issuer declines) → declined (to confirm) (support to confirm) | response_check | V | 1: not stated by the spec (FLAG) | pending_sme |

### BR33_TS7 BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR33_TS7_TC1 | TC-011503 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Loyalty Advice Function → approved (support to confirm) | happy_path | V | 1: not stated by the spec (FLAG) | pending_sme |
| BR33_TS7_TC2 | TC-011505 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Loyalty Advice Function, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | V -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR33_TS7_TC3 | TC-011506 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Manual / Keyed Loyalty Advice Function (card issuer declines) → declined (to confirm) (support to confirm) | response_check | V | 1: not stated by the spec (FLAG) | pending_sme |

### BR33_TS8 BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR33_TS8_TC1 | TC-011507 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Loyalty Advice Function → approved (support to confirm) | happy_path | V | 1: not stated by the spec (FLAG) | pending_sme |
| BR33_TS8_TC2 | TC-011508 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Loyalty Advice Function, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | V -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR33_TS8_TC3 | TC-011509 | BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Contactless Mobile Commerce Device Loyalty Advice Function (card issuer declines) → declined (to confirm) (support to confirm) | response_check | V | 1: not stated by the spec (FLAG) | pending_sme |

## Scenarios without test cases

- BR33_TS9 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe
- BR33_TS10 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe
- BR33_TS11 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed
- BR33_TS12 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device
- BR33_TS13 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe
- BR33_TS14 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe
- BR33_TS15 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed
- BR33_TS16 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device
- BR33_TS17 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe
- BR33_TS18 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe
- BR33_TS19 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed
- BR33_TS20 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device
- BR33_TS21 BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Magnetic Stripe
- BR33_TS22 BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Contactless Magnetic Stripe
- BR33_TS23 BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Manual / Keyed
- BR33_TS24 BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Contactless Mobile Commerce Device
- BR33_TS25 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe
- BR33_TS26 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe
- BR33_TS27 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed
- BR33_TS28 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device
- BR33_TS29 BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Magnetic Stripe
- BR33_TS30 BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Contactless Magnetic Stripe
- BR33_TS31 BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Manual / Keyed
- BR33_TS32 BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Contactless Mobile Commerce Device
- BR33_TS33 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe
- BR33_TS34 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe
- BR33_TS35 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed
- BR33_TS36 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device
- BR33_TS37 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe
- BR33_TS38 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe
- BR33_TS39 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed
- BR33_TS40 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device
- BR33_TS41 BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Magnetic Stripe
- BR33_TS42 BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Contactless Magnetic Stripe
- BR33_TS43 BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Manual / Keyed
- BR33_TS44 BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Contactless Mobile Commerce Device
- BR33_TS45 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Magnetic Stripe
- BR33_TS46 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Magnetic Stripe
- BR33_TS47 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Manual / Keyed
- BR33_TS48 BUYPASS ATL105 First Data Loyalty solutions Loyalty Purchase/Capture – Contactless Mobile Commerce Device
- BR33_TS49 BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Magnetic Stripe
- BR33_TS50 BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Contactless Magnetic Stripe
- BR33_TS51 BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Manual / Keyed
- BR33_TS52 BUYPASS ATL105 First Data Loyalty solutions Loyalty Loyalty Advice Function – Contactless Mobile Commerce Device

## Planned but not generated

- BR33_TS1 G-DT-b3eae94f74: leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR33_TS1 G-RC-f2dcb9274c: leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS1 G-RC-5749d64416: leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS1 G-RC-901475ee84: leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS1 G-RC-f0d64c57c8: leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS1 G-RC-439bfa2f71: leg 1: Table 004 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 15 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR33_TS2 G-DT-b3eae94f74: leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR33_TS2 G-RC-f2dcb9274c: leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS2 G-RC-5749d64416: leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS2 G-RC-901475ee84: leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS2 G-RC-f0d64c57c8: leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS2 G-RC-439bfa2f71: leg 1: Table 004 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 26 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR33_TS3 G-DT-b3eae94f74: leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR33_TS3 G-RC-f2dcb9274c: leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS3 G-RC-5749d64416: leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS3 G-RC-901475ee84: leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS3 G-RC-f0d64c57c8: leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS3 G-RC-439bfa2f71: leg 1: Table 004 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 26 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR33_TS4 G-DT-b3eae94f74: leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR33_TS4 G-RC-f2dcb9274c: leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS4 G-RC-5749d64416: leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS4 G-RC-901475ee84: leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS4 G-RC-f0d64c57c8: leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS4 G-RC-439bfa2f71: leg 1: Table 004 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR33_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR33_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 85 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR33_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR33_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 85 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR33_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR33_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 84 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR33_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR33_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 85 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR33_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR33_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR33_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR33_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR33_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR33_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR33_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR33_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR33_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR33_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR33_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR33_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR33_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR33_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR33_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR33_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR33_TS33 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR33_TS33 G-RC-901475ee84: leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS33 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR33_TS34 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR33_TS34 G-RC-901475ee84: leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS34 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR33_TS35 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR33_TS35 G-RC-901475ee84: leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS35 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR33_TS36 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR33_TS36 G-RC-901475ee84: leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111
- BR33_TS36 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR33_TS17 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS18 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS19 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS20 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS21 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS22 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS23 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS24 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS25 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS26 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS27 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS28 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS29 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS30 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS31 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS32 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS37 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS38 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS39 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS40 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS41 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS42 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS43 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS44 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS45 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS46 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS47 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS48 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS49 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS50 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS51 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR33_TS52 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

8 of 8 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (12)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111 |
| scenario_without_test_cases | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111 |
| scenario_without_test_cases | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-MANUAL@PETROLEUM-ATTENDED | leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111 |
| scenario_without_test_cases | TS-ATL105-LOYALTY-FIRST_DATA_LOYALTY_SOLUTIONS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | leg 1: Table 003 is triggered by its configured leg facts, but Loyalty Card Transaction Request cannot carry segment 111 |
