# Test cases - BR12 BUYPASS ATL105 Interlink PINless POS Debit

Build `pinless-cardtype-fix-10b8b55f17`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 75 |
| Test cases | 121 |
| By status | pending_sme: 121 |
| By polarity | Positive: 107, Negative: 14 |
| Verification | PASS: 121 |
| Verification level | PASS: 111, PASS_WITH_ADVISORIES: 10 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 57, ASSERT: 58, INFER: 6 |
| Scenarios with test cases | 10 / 75 |
| Validation | 9 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 45 |
| alternate_path Alternate path | 6 |
| decision_table Decision table | 6 |
| valid_flow Valid flow | 15 |
| fault_recovery Fault / recovery | 10 |
| idempotency_retry Idempotency / duplicate / retry | 5 |
| running_total Running total / state | 10 |
| response_check Response / oracle check | 16 |
| single_rule_broken Single rule broken | 8 |

## BR12 BUYPASS ATL105 Interlink PINless POS Debit


### BR12_TS1 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR12_TS1_TC1 | TC-052577 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Terminal Identifier one byte over its documented maximum length (22) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR12_TS1_TC2 | TC-052580 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Approval Number contains a character outside its character type (AN) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR12_TS1_TC3 | TC-052579 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined | single_rule_broken | EMV Financial Transaction Request | 1 (FLAG) | pending_sme |
| BR12_TS1_TC4 | TC-052438 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR12_TS1_TC5 | TC-052439 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC6 | TC-052440 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC7 | TC-052441 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC8 | TC-052442 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC9 | TC-052443 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC10 | TC-052444 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC11 | TC-052445 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC12 | TC-052446 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC13 | TC-052447 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC14 | TC-052448 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC15 | TC-052449 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides | decision_table | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR12_TS1_TC16 | TC-052450 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC17 | TC-052451 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] | valid_flow | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC18 | TC-052452 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC19 | TC-052453 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC20 | TC-052454 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC21 | TC-052455 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC22 | TC-052456 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: no response expected ; 2: no response expected ; 3: no response expected ; 4: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR12_TS1_TC23 | TC-052457 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR12_TS1_TC24 | TC-052458 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC25 | TC-052460 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS1_TC26 | TC-052461 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR12_TS2 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR12_TS2_TC1 | TC-052581 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Local Date and Local Time one byte over its documented maximum length (10) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR12_TS2_TC2 | TC-052576 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field Terminal Identifier sent empty → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR12_TS2_TC3 | TC-052462 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR12_TS2_TC4 | TC-052463 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS2_TC5 | TC-052464 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS2_TC6 | TC-052465 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS2_TC7 | TC-052466 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS2_TC8 | TC-052467 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS2_TC9 | TC-052468 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS2_TC10 | TC-052469 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS2_TC11 | TC-052470 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS2_TC12 | TC-052471 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS2_TC13 | TC-052472 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS2_TC14 | TC-052473 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS2_TC15 | TC-052474 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] | valid_flow | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR12_TS2_TC16 | TC-052475 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR12_TS2_TC17 | TC-052476 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR12_TS2_TC18 | TC-052477 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR12_TS2_TC19 | TC-052478 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR12_TS2_TC20 | TC-052479 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: no response expected ; 2: no response expected ; 3: no response expected ; 4: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR12_TS2_TC21 | TC-052480 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR12_TS2_TC22 | TC-052481 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS2_TC23 | TC-052483 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS2_TC24 | TC-052484 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR12_TS3 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR12_TS3_TC1 | TC-052485 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR12_TS3_TC2 | TC-052486 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS3_TC3 | TC-052487 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS3_TC4 | TC-052488 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS3_TC5 | TC-052489 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS3_TC6 | TC-052491 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS3_TC7 | TC-052492 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS3_TC8 | TC-052496 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR12_TS3_TC9 | TC-052497 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS3_TC10 | TC-052498 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | pending_sme |
| BR12_TS3_TC11 | TC-052499 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] | valid_flow | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR12_TS3_TC12 | TC-052500 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR12_TS3_TC13 | TC-052501 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR12_TS3_TC14 | TC-052502 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR12_TS3_TC15 | TC-052503 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR12_TS3_TC16 | TC-052504 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: no response expected ; 2: no response expected ; 3: no response expected ; 4: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR12_TS3_TC17 | TC-052505 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR12_TS3_TC18 | TC-052508 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS3_TC19 | TC-052509 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR12_TS3_TC20 | TC-052510 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS3_TC21 | TC-052511 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS3_TC22 | TC-052512 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS3_TC23 | TC-052513 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS3_TC24 | TC-052514 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR12_TS4 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR12_TS4_TC1 | TC-052515 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC2 | TC-052517 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC3 | TC-052518 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC4 | TC-052519 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC5 | TC-052521 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC6 | TC-052522 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC7 | TC-052526 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] (support to confirm) | valid_flow | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC8 | TC-052527 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC9 | TC-052528 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC10 | TC-052529 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC11 | TC-052530 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC12 | TC-052531 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: no response expected ; 2: no response expected ; 3: no response expected ; 4: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR12_TS4_TC13 | TC-052532 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC14 | TC-052534 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC15 | TC-052535 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS4_TC16 | TC-052536 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR12_TS5 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR12_TS5_TC1 | TC-052537 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS5_TC2 | TC-052539 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS5_TC3 | TC-052540 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS5_TC4 | TC-052541 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS5_TC5 | TC-052543 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS5_TC6 | TC-052544 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS5_TC7 | TC-052548 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Valid flow] (support to confirm) | valid_flow | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS5_TC8 | TC-052549 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS5_TC9 | TC-052550 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS5_TC10 | TC-052551 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR12_TS5_TC11 | TC-052552 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved [technique Fault / recovery] (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS5_TC12 | TC-052553 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: no response expected ; 2: no response expected ; 3: no response expected ; 4: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR12_TS5_TC13 | TC-052554 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS5_TC14 | TC-052556 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS5_TC15 | TC-052557 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS5_TC16 | TC-052558 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR12_TS6 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contact Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR12_TS6_TC1 | TC-052559 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR12_TS6_TC2 | TC-052560 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR12_TS7 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR12_TS7_TC1 | TC-052578 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Terminal Identifier omitted → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR12_TS7_TC2 | TC-052575 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR12_TS7_TC3 | TC-052562 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR12_TS7_TC4 | TC-052563 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR12_TS8 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR12_TS8_TC1 | TC-052565 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR12_TS8_TC2 | TC-052566 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR12_TS8_TC3 | TC-052568 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm) | single_rule_broken | 7 -> U | 1: 0 (ASSERT) ; 2: 1 (FLAG) | pending_sme |

### BR12_TS9 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR12_TS9_TC1 | TC-052569 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS9_TC2 | TC-052570 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS9_TC3 | TC-052571 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR12_TS10 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR12_TS10_TC1 | TC-052572 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR12_TS10_TC2 | TC-052573 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR12_TS10_TC3 | TC-052574 | BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

## Scenarios without test cases

- BR12_TS11 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip
- BR12_TS12 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip
- BR12_TS13 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR12_TS14 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR12_TS15 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback
- BR12_TS16 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip
- BR12_TS17 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip
- BR12_TS18 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR12_TS19 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR12_TS20 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback
- BR12_TS21 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contact Chip
- BR12_TS22 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip
- BR12_TS23 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe
- BR12_TS24 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR12_TS25 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback
- BR12_TS26 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip
- BR12_TS27 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip
- BR12_TS28 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR12_TS29 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR12_TS30 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback
- BR12_TS31 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contact Chip
- BR12_TS32 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip
- BR12_TS33 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe
- BR12_TS34 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR12_TS35 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback
- BR12_TS36 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip
- BR12_TS37 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip
- BR12_TS38 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR12_TS39 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR12_TS40 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback
- BR12_TS41 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contact Chip
- BR12_TS42 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip
- BR12_TS43 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe
- BR12_TS44 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR12_TS45 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback
- BR12_TS46 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip
- BR12_TS47 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip
- BR12_TS48 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR12_TS49 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR12_TS50 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback
- BR12_TS51 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contact Chip
- BR12_TS52 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip
- BR12_TS53 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe
- BR12_TS54 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR12_TS55 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback
- BR12_TS56 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip
- BR12_TS57 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip
- BR12_TS58 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR12_TS59 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR12_TS60 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback
- BR12_TS61 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contact Chip
- BR12_TS62 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip
- BR12_TS63 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe
- BR12_TS64 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR12_TS65 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback
- BR12_TS66 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contact Chip
- BR12_TS67 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – EMV Contactless Chip
- BR12_TS68 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR12_TS69 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR12_TS70 BUYPASS ATL105 Interlink PINless POS Debit Purchase/Capture – Chip Fallback
- BR12_TS71 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contact Chip
- BR12_TS72 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – EMV Contactless Chip
- BR12_TS73 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Magnetic Stripe
- BR12_TS74 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR12_TS75 BUYPASS ATL105 Interlink PINless POS Debit Merchandise Return – Chip Fallback

## Planned but not generated

- BR12_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 23 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS3 G-HP-3ae9d52bbf: leg 1 is a REVERSAL follow-on with no original leg in the same flow: a follow-on is only sent after its original (Sequence Number persists from the initial request, p.409)
- BR12_TS3 G-HP-6869eab52b: leg 1 is a CANCELLATION follow-on with no original leg in the same flow: a follow-on is only sent after its original (Sequence Number persists from the initial request, p.409)
- BR12_TS3 G-HP-694f4509b7: TRANSACTION_IDENTITY_AWAITING: ELECTRONIC_VOUCHER transaction code is only stated for {'network': ['NEVADA', 'KENTUCKY', 'ACS_WIC']} (p.120: '0086 eWIC Voucher Clear'); confirm this subject's code with the SME
- BR12_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 14 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 75 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 75 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 74 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 75 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 75 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS23 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS23 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS24 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS24 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS25 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS25 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS46 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS46 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS47 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS47 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS48 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS48 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS49 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS49 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS50 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS50 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS51 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS51 : TEMPLATE_NOT_FOR_SCENARIO: 7 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS52 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS52 : TEMPLATE_NOT_FOR_SCENARIO: 7 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS53 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS53 : TEMPLATE_NOT_FOR_SCENARIO: 7 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS54 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS54 : TEMPLATE_NOT_FOR_SCENARIO: 7 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS55 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR12_TS55 : TEMPLATE_NOT_FOR_SCENARIO: 7 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR12_TS26 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS27 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS28 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS29 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS30 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS31 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS32 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS33 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS34 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS35 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS36 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS37 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS38 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS39 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS40 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS41 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS42 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS43 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS44 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS45 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS56 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS57 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS58 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS59 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS60 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS61 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS62 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS63 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS64 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS65 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS66 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS67 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS68 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS69 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS70 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS71 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS72 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS73 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS74 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR12_TS75 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

5 of 5 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (25)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-INTERLINK-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |

## Validation findings

- T3_entry_lifecycle: TC-052499 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-052500 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-052502 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-052502 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-052503 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-052504 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-052504 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-052504 step 4: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-052568 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
