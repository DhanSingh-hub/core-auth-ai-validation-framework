# Test cases - BR1 BUYPASS ATL105 STAR Signature Debit Signature Debit

Build `regen-star-signature-debit-signature-debit-2da94f9e48`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 105 |
| Test cases | 305 |
| By status | pending_sme: 304, blocked_no_test_data: 1 |
| By polarity | Positive: 277, Negative: 28 |
| Verification | PASS: 305 |
| Verification level | PASS_WITH_ADVISORIES: 305 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 205, ASSERT: 82, INFER: 18 |
| Scenarios with test cases | 14 / 105 |
| Validation | 25 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 75 |
| alternate_path Alternate path | 21 |
| decision_table Decision table | 16 |
| valid_flow Valid flow | 81 |
| fault_recovery Fault / recovery | 14 |
| idempotency_retry Idempotency / duplicate / retry | 7 |
| running_total Running total / state | 35 |
| pairwise Interaction (pairwise) | 9 |
| response_check Response / oracle check | 36 |
| invalid_transition Invalid state transition | 7 |
| single_rule_broken Single rule broken | 4 |

## BR1 BUYPASS ATL105 STAR Signature Debit Signature Debit


### BR1_TS1 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS1_TC1 | TC-041597 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined | single_rule_broken | EMV Financial Transaction Request | 1 (FLAG) | pending_sme |
| BR1_TS1_TC2 | TC-041286 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS1_TC3 | TC-041287 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC4 | TC-041288 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC5 | TC-041289 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC6 | TC-041290 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC7 | TC-041291 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC8 | TC-041292 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC9 | TC-041293 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC10 | TC-041294 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC11 | TC-041295 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC12 | TC-041296 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC13 | TC-041297 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC14 | TC-041298 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC15 | TC-041299 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides | decision_table | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR1_TS1_TC16 | TC-041300 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC17 | TC-041301 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC18 | TC-041302 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] | valid_flow | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC19 | TC-041303 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS1_TC20 | TC-041304 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC21 | TC-041305 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC22 | TC-041306 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC23 | TC-041307 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC24 | TC-041308 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: no response expected ; 2: no response expected ; 3: no response expected ; 4: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR1_TS1_TC25 | TC-041309 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS1_TC26 | TC-041310 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS1_TC27 | TC-041311 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with online pin → approved (to confirm) | pairwise | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS1_TC28 | TC-041312 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC29 | TC-041314 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS1_TC30 | TC-041315 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR1_TS2 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS2_TC1 | TC-041595 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture EMV Card Sequence Number value not in its documented valid values → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR1_TS2_TC2 | TC-041316 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS2_TC3 | TC-041317 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC4 | TC-041318 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC5 | TC-041319 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC6 | TC-041320 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC7 | TC-041321 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC8 | TC-041322 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC9 | TC-041323 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC10 | TC-041324 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC11 | TC-041325 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC12 | TC-041326 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC13 | TC-041327 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC14 | TC-041328 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC15 | TC-041329 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC16 | TC-041330 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC17 | TC-041331 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] | valid_flow | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC18 | TC-041332 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS2_TC19 | TC-041333 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC20 | TC-041334 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC21 | TC-041335 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC22 | TC-041336 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC23 | TC-041337 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: no response expected ; 2: no response expected ; 3: no response expected ; 4: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR1_TS2_TC24 | TC-041338 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS2_TC25 | TC-041339 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS2_TC26 | TC-041340 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture on a POS terminal with online pin → approved (to confirm) | pairwise | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS2_TC27 | TC-041341 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC28 | TC-041343 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS2_TC29 | TC-041344 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR1_TS3 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS3_TC1 | TC-041345 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS3_TC2 | TC-041346 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC3 | TC-041347 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC4 | TC-041348 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC5 | TC-041349 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC6 | TC-041350 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Terminal Capability Codes → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC7 | TC-041351 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC8 | TC-041352 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC9 | TC-041353 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Clerk ID → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC10 | TC-041354 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Sub Table ID "18" → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC11 | TC-041355 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC12 | TC-041356 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS3_TC13 | TC-041357 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC14 | TC-041358 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC15 | TC-041359 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | pending_sme |
| BR1_TS3_TC16 | TC-041360 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC17 | TC-041361 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] | valid_flow | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC18 | TC-041362 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS3_TC19 | TC-041363 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC20 | TC-041364 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC21 | TC-041365 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC22 | TC-041366 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC23 | TC-041367 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: no response expected ; 2: no response expected ; 3: no response expected ; 4: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR1_TS3_TC24 | TC-041368 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS3_TC25 | TC-041369 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS3_TC26 | TC-041370 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture on a POS terminal with online pin → approved (to confirm) | pairwise | 0 | 1: 0 (FLAG) | pending_sme |
| BR1_TS3_TC27 | TC-041371 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (Additional Information Data Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC28 | TC-041373 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC29 | TC-041374 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR1_TS3_TC30 | TC-041375 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS3_TC31 | TC-041376 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS3_TC32 | TC-041377 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return (support to confirm) → outcome awaits SME | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS3_TC33 | TC-041378 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS3_TC34 | TC-041379 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR1_TS4 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS4_TC1 | TC-041380 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS4_TC2 | TC-041381 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS4_TC3 | TC-041382 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS4_TC4 | TC-041383 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS4_TC5 | TC-041384 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS4_TC6 | TC-041385 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Terminal Capability Codes → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS4_TC7 | TC-041386 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS4_TC8 | TC-041387 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS4_TC9 | TC-041388 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Clerk ID → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS4_TC10 | TC-041389 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Sub Table ID "18" → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS4_TC11 | TC-041390 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS4_TC12 | TC-041391 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS4_TC13 | TC-041392 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS4_TC14 | TC-041393 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] (support to confirm) | valid_flow | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS4_TC15 | TC-041394 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS4_TC16 | TC-041395 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS4_TC17 | TC-041396 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS4_TC18 | TC-041397 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS4_TC19 | TC-041398 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS4_TC20 | TC-041399 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: no response expected ; 2: no response expected ; 3: no response expected ; 4: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR1_TS4_TC21 | TC-041400 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS4_TC22 | TC-041401 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS4_TC23 | TC-041402 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture on a POS terminal with online pin → approved (to confirm) (support to confirm) | pairwise | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS4_TC24 | TC-041403 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (Additional Information Data Segment returned) → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS4_TC25 | TC-041404 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS4_TC26 | TC-041405 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS4_TC27 | TC-041406 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR1_TS5 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS5_TC1 | TC-041407 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS5_TC2 | TC-041408 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Point-of-Service Entry Mode Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS5_TC3 | TC-041409 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS5_TC4 | TC-041410 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS5_TC5 | TC-041411 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS5_TC6 | TC-041412 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Point-of-Service Terminal Capability Codes → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS5_TC7 | TC-041413 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS5_TC8 | TC-041414 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS5_TC9 | TC-041415 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture via the alternate path for Clerk ID → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS5_TC10 | TC-041416 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture via the alternate path for Sub Table ID "18" → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS5_TC11 | TC-041417 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS5_TC12 | TC-041418 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS5_TC13 | TC-041419 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS5_TC14 | TC-041420 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] (support to confirm) | valid_flow | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS5_TC15 | TC-041421 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS5_TC16 | TC-041422 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS5_TC17 | TC-041423 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS5_TC18 | TC-041424 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS5_TC19 | TC-041425 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS5_TC20 | TC-041426 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: no response expected ; 2: no response expected ; 3: no response expected ; 4: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR1_TS5_TC21 | TC-041427 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS5_TC22 | TC-041428 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS5_TC23 | TC-041429 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture on a POS terminal with online pin → approved (to confirm) (support to confirm) | pairwise | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS5_TC24 | TC-041430 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (Additional Information Data Segment returned) → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS5_TC25 | TC-041431 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS5_TC26 | TC-041432 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS5_TC27 | TC-041433 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR1_TS6 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS6_TC1 | TC-041434 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS6_TC2 | TC-041435 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Point-of-Service Entry Mode Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS6_TC3 | TC-041436 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS6_TC4 | TC-041437 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS6_TC5 | TC-041438 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS6_TC6 | TC-041439 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Point-of-Service Terminal Capability Codes → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS6_TC7 | TC-041440 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS6_TC8 | TC-041441 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS6_TC9 | TC-041442 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture via the alternate path for Clerk ID → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS6_TC10 | TC-041443 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture via the alternate path for Sub Table ID "18" → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS6_TC11 | TC-041444 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS6_TC12 | TC-041445 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS6_TC13 | TC-041446 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS6_TC14 | TC-041447 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] (support to confirm) | valid_flow | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS6_TC15 | TC-041448 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS6_TC16 | TC-041449 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS6_TC17 | TC-041450 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS6_TC18 | TC-041451 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS6_TC19 | TC-041452 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS6_TC20 | TC-041453 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: no response expected ; 2: no response expected ; 3: no response expected ; 4: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR1_TS6_TC21 | TC-041454 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS6_TC22 | TC-041455 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS6_TC23 | TC-041456 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture on a POS terminal with online pin → approved (to confirm) (support to confirm) | pairwise | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS6_TC24 | TC-041457 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (Additional Information Data Segment returned) → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS6_TC25 | TC-041458 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS6_TC26 | TC-041459 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS6_TC27 | TC-041460 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR1_TS7 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS7_TC1 | TC-041461 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS7_TC2 | TC-041462 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Point-of-Service Entry Mode Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS7_TC3 | TC-041463 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS7_TC4 | TC-041464 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS7_TC5 | TC-041465 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS7_TC6 | TC-041466 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Point-of-Service Terminal Capability Codes → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS7_TC7 | TC-041467 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS7_TC8 | TC-041468 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS7_TC9 | TC-041469 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture via the alternate path for Clerk ID → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS7_TC10 | TC-041470 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture via the alternate path for Sub Table ID "18" → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS7_TC11 | TC-041471 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS7_TC12 | TC-041472 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS7_TC13 | TC-041473 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR1_TS7_TC14 | TC-041474 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS7_TC15 | TC-041475 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] (support to confirm) | valid_flow | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS7_TC16 | TC-041476 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS7_TC17 | TC-041477 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS7_TC18 | TC-041478 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS7_TC19 | TC-041479 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS7_TC20 | TC-041480 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS7_TC21 | TC-041481 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: no response expected ; 2: no response expected ; 3: no response expected ; 4: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR1_TS7_TC22 | TC-041482 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS7_TC23 | TC-041483 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS7_TC24 | TC-041484 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture on a POS terminal with online pin → approved (to confirm) (support to confirm) | pairwise | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS7_TC25 | TC-041485 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (Additional Information Data Segment returned) → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS7_TC26 | TC-041486 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS7_TC27 | TC-041487 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS7_TC28 | TC-041488 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR1_TS8 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS8_TC1 | TC-041596 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only Terminal Identifier one byte over its documented maximum length (22) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR1_TS8_TC2 | TC-041598 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only Approval Number contains a character outside its character type (AN) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR1_TS8_TC3 | TC-041489 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR1_TS8_TC4 | TC-041490 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR1_TS8_TC5 | TC-041491 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS8_TC6 | TC-041492 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS8_TC7 | TC-041493 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR1_TS8_TC8 | TC-041494 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: no response expected ; 3: approved_or_unmatched (any of ) (INFER) | pending_sme |
| BR1_TS8_TC9 | TC-041495 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS8_TC10 | TC-041496 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS8_TC11 | TC-041497 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS8_TC12 | TC-041498 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS8_TC13 | TC-041499 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR1_TS8_TC14 | TC-041500 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS8_TC15 | TC-041501 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS8_TC16 | TC-041502 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS8_TC17 | TC-041503 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved | pairwise | 3 | 1: 2 (ASSERT) | pending_sme |
| BR1_TS8_TC18 | TC-041504 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR1_TS9 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS9_TC1 | TC-041506 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR1_TS9_TC2 | TC-041507 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR1_TS9_TC3 | TC-041508 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS9_TC4 | TC-041509 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS9_TC5 | TC-041510 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR1_TS9_TC6 | TC-041511 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: no response expected ; 3: approved_or_unmatched (any of ) (INFER) | pending_sme |
| BR1_TS9_TC7 | TC-041512 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS9_TC8 | TC-041513 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS9_TC9 | TC-041514 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS9_TC10 | TC-041515 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS9_TC11 | TC-041516 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR1_TS9_TC12 | TC-041517 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS9_TC13 | TC-041518 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS9_TC14 | TC-041519 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS9_TC15 | TC-041520 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved | pairwise | 3 | 1: 2 (ASSERT) | pending_sme |
| BR1_TS9_TC16 | TC-041521 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR1_TS10 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS10_TC1 | TC-041523 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR1_TS10_TC2 | TC-041524 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR1_TS10_TC3 | TC-041525 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR1_TS10_TC4 | TC-041526 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR1_TS10_TC5 | TC-041527 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR1_TS10_TC6 | TC-041528 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: no response expected ; 3: approved_or_unmatched (any of ) (INFER) | pending_sme |
| BR1_TS10_TC7 | TC-041529 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS10_TC8 | TC-041530 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR1_TS10_TC9 | TC-041531 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR1_TS10_TC10 | TC-041532 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS10_TC11 | TC-041533 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS10_TC12 | TC-041534 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR1_TS10_TC13 | TC-041535 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR1_TS11 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS11_TC1 | TC-041537 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS11_TC2 | TC-041538 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS11_TC3 | TC-041539 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS11_TC4 | TC-041540 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS11_TC5 | TC-041541 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS11_TC6 | TC-041542 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS11_TC7 | TC-041543 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS11_TC8 | TC-041544 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS11_TC9 | TC-041545 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS11_TC10 | TC-041546 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS11_TC11 | TC-041547 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS11_TC12 | TC-041548 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS11_TC13 | TC-041549 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS11_TC14 | TC-041550 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR1_TS12 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS12_TC1 | TC-041551 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS12_TC2 | TC-041552 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS12_TC3 | TC-041553 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS12_TC4 | TC-041554 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS12_TC5 | TC-041555 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS12_TC6 | TC-041556 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS12_TC7 | TC-041557 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS12_TC8 | TC-041558 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS12_TC9 | TC-041559 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS12_TC10 | TC-041560 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS12_TC11 | TC-041561 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS12_TC12 | TC-041562 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS12_TC13 | TC-041563 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS12_TC14 | TC-041564 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR1_TS13 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS13_TC1 | TC-041565 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS13_TC2 | TC-041566 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS13_TC3 | TC-041567 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS13_TC4 | TC-041568 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS13_TC5 | TC-041569 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS13_TC6 | TC-041570 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS13_TC7 | TC-041571 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS13_TC8 | TC-041572 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS13_TC9 | TC-041573 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS13_TC10 | TC-041574 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS13_TC11 | TC-041575 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS13_TC12 | TC-041576 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS13_TC13 | TC-041577 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS13_TC14 | TC-041578 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR1_TS14 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR1_TS14_TC1 | TC-041579 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS14_TC2 | TC-041580 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR1_TS14_TC3 | TC-041581 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS14_TC4 | TC-041582 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS14_TC5 | TC-041583 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS14_TC6 | TC-041584 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (no response), then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS14_TC7 | TC-041585 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS14_TC8 | TC-041586 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS14_TC9 | TC-041587 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS14_TC10 | TC-041588 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS14_TC11 | TC-041589 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR1_TS14_TC12 | TC-041590 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS14_TC13 | TC-041591 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR1_TS14_TC14 | TC-041592 | BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

## Scenarios without test cases

- BR1_TS15 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip
- BR1_TS16 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip
- BR1_TS17 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe
- BR1_TS18 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe
- BR1_TS19 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed
- BR1_TS20 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback
- BR1_TS21 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR1_TS22 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip
- BR1_TS23 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip
- BR1_TS24 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe
- BR1_TS25 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe
- BR1_TS26 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed
- BR1_TS27 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback
- BR1_TS28 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device
- BR1_TS29 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip
- BR1_TS30 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip
- BR1_TS31 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe
- BR1_TS32 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe
- BR1_TS33 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed
- BR1_TS34 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback
- BR1_TS35 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR1_TS36 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip
- BR1_TS37 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip
- BR1_TS38 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe
- BR1_TS39 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe
- BR1_TS40 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed
- BR1_TS41 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback
- BR1_TS42 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR1_TS43 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip
- BR1_TS44 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip
- BR1_TS45 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe
- BR1_TS46 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe
- BR1_TS47 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed
- BR1_TS48 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback
- BR1_TS49 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device
- BR1_TS50 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip
- BR1_TS51 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip
- BR1_TS52 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe
- BR1_TS53 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe
- BR1_TS54 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed
- BR1_TS55 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback
- BR1_TS56 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR1_TS57 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip
- BR1_TS58 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip
- BR1_TS59 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe
- BR1_TS60 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe
- BR1_TS61 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed
- BR1_TS62 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback
- BR1_TS63 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device
- BR1_TS64 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip
- BR1_TS65 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip
- BR1_TS66 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe
- BR1_TS67 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe
- BR1_TS68 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed
- BR1_TS69 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback
- BR1_TS70 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR1_TS71 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip
- BR1_TS72 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip
- BR1_TS73 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe
- BR1_TS74 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe
- BR1_TS75 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed
- BR1_TS76 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback
- BR1_TS77 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device
- BR1_TS78 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip
- BR1_TS79 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip
- BR1_TS80 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe
- BR1_TS81 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe
- BR1_TS82 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed
- BR1_TS83 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback
- BR1_TS84 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR1_TS85 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip
- BR1_TS86 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip
- BR1_TS87 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe
- BR1_TS88 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe
- BR1_TS89 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed
- BR1_TS90 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback
- BR1_TS91 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device
- BR1_TS92 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip
- BR1_TS93 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip
- BR1_TS94 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe
- BR1_TS95 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe
- BR1_TS96 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed
- BR1_TS97 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback
- BR1_TS98 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR1_TS99 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip
- BR1_TS100 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip
- BR1_TS101 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe
- BR1_TS102 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe
- BR1_TS103 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed
- BR1_TS104 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback
- BR1_TS105 BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device

## Planned but not generated

- BR1_TS1 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS1 G-VF-9a8f325d37: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 34 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS2 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS2 G-VF-9a8f325d37: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 35 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS3 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS3 G-VF-9a8f325d37: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS3 G-HP-694f4509b7: TRANSACTION_IDENTITY_AWAITING: ELECTRONIC_VOUCHER transaction code is only stated for {'network': ['NEVADA', 'KENTUCKY', 'ACS_WIC']} (p.120: '0086 eWIC Voucher Clear'); confirm this subject's code with the SME
- BR1_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 30 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS4 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS4 G-VF-9a8f325d37: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 39 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS5 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS5 G-VF-9a8f325d37: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 40 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS6 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS6 G-VF-9a8f325d37: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 39 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS7 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS7 G-VF-9a8f325d37: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR1_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 40 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 80 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 80 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 83 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 83 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 83 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 83 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 83 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS15 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS15 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS16 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS16 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS17 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS17 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS18 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS18 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS19 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS19 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS20 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS20 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS21 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS21 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS22 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS22 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS23 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS23 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS23 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS23 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS24 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS24 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS24 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS24 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS25 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS25 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS25 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS25 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS26 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS26 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS26 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS26 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS27 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS27 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS27 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS27 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS28 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS28 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR1_TS28 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS28 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS29 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR1_TS29 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR1_TS29 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS29 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS30 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR1_TS30 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR1_TS30 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS30 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS31 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR1_TS31 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR1_TS31 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS31 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS32 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR1_TS32 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR1_TS32 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS32 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS33 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR1_TS33 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR1_TS33 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS33 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS34 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR1_TS34 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR1_TS34 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS34 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS35 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR1_TS35 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR1_TS35 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS35 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS64 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS64 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS64 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS64 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS65 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS65 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS65 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS65 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS66 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS66 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS66 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS66 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS67 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS67 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS67 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS67 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS68 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS68 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS68 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS68 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS69 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS69 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS69 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS69 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS70 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS70 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS70 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS70 : TEMPLATE_NOT_FOR_SCENARIO: 4 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS71 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS71 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS71 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS71 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS72 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS72 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS72 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS72 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS73 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS73 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS73 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS73 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS74 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS74 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS74 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS74 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS75 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS75 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS75 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS75 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS76 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS76 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS76 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS76 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS77 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS77 G-VF-9a8f325d37: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR1_TS77 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR1_TS77 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR1_TS36 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS37 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS38 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS39 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS40 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS41 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS42 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS43 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS44 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS45 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS46 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS47 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS48 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS49 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS50 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS51 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS52 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS53 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS54 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS55 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS56 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS57 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS58 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS59 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS60 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS61 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS62 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS63 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS78 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS79 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS80 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS81 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS82 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS83 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS84 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS85 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS86 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS87 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS88 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS89 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS90 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS91 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS92 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS93 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS94 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS95 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS96 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS97 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS98 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS99 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS100 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS101 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS102 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS103 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS104 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR1_TS105 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

21 of 21 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (35)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-SIGNATURE_DEBIT-STAR_SIGNATURE_DEBIT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |

## Validation findings

- T3_entry_lifecycle: TC-041360 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-041361 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-041362 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-041363 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-041365 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-041365 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-041366 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-041367 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-041367 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-041367 step 4: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-041368 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-041473 step 1: required Segment 123 not populated
- T3_entry_lifecycle: TC-041525 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-041526 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-041527 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-041527 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-041528 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-041528 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-041529 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-041530 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-041531 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-041531 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-041532 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-041533 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-041535 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
