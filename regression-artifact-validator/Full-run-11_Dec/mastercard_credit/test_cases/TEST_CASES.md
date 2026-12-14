# Test cases - BR3 BUYPASS ATL105 MasterCard Credit

Build `full-atl105-e255b98c91`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 231 |
| Test cases | 606 |
| By status | pending_sme: 580, blocked_verification: 20, blocked_no_test_data: 6 |
| By polarity | Positive: 527, Negative: 79 |
| Verification | PASS: 586, REJECT: 20 |
| Verification level | PASS: 530, REJECT: 20, PASS_WITH_ADVISORIES: 56 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 251, ASSERT: 247, INFER: 108 |
| Scenarios with test cases | 48 / 231 |
| Validation | 44 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 126 |
| alternate_path Alternate path | 10 |
| decision_table Decision table | 75 |
| valid_flow Valid flow | 168 |
| fault_recovery Fault / recovery | 12 |
| idempotency_retry Idempotency / duplicate / retry | 8 |
| running_total Running total / state | 84 |
| pairwise Interaction (pairwise) | 10 |
| response_check Response / oracle check | 81 |
| issuer_outcome Issuer outcome | 2 |
| invalid_transition Invalid state transition | 15 |
| single_rule_broken Single rule broken | 15 |

## BR3 BUYPASS ATL105 MasterCard Credit


### BR3_TS1 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS1_TC1 | TC-002115 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined | single_rule_broken | EMV Financial Transaction Request | 1 (FLAG) | pending_sme |
| BR3_TS1_TC2 | TC-001415 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR3_TS1_TC3 | TC-001416 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC4 | TC-001417 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC5 | TC-001418 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC6 | TC-001419 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC7 | TC-001420 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC8 | TC-001421 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC9 | TC-001422 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC10 | TC-001423 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC11 | TC-001424 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Transaction Link Identifier → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC12 | TC-001425 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Future Transaction Amount → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC13 | TC-001426 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC14 | TC-001427 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contact Chip @ General Retail · attended POS #1] | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC15 | TC-001428 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contact Chip @ General Retail · attended POS 'Alternate Routing Fallback Indicator is optional with value' #2] | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC16 | TC-001429 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC17 | TC-001430 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC18 | TC-001431 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR3_TS1_TC19 | TC-001432 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cof = initial → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC20 | TC-001433 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC21 | TC-001434 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR3_TS1_TC22 | TC-001435 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR3_TS1_TC23 | TC-001436 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR3_TS1_TC24 | TC-001437 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides | decision_table | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR3_TS1_TC25 | TC-001438 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC26 | TC-001439 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC27 | TC-001440 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC28 | TC-001441 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC29 | TC-001442 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC30 | TC-001443 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC31 | TC-001444 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC32 | TC-001445 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC33 | TC-001446 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR3_TS1_TC34 | TC-001447 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS1_TC35 | TC-001448 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS1_TC36 | TC-001449 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS1_TC37 | TC-001450 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with online pin → approved | pairwise | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC38 | TC-001451 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC39 | TC-001452 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR3_TS1_TC40 | TC-001453 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm) | response_check | 0 | 1: 0 (FLAG) | pending_sme |
| BR3_TS1_TC41 | TC-001454 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS1_TC42 | TC-001455 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 0 | 1: 4 (ASSERT) | pending_sme |
| BR3_TS1_TC43 | TC-001456 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | blocked_verification |
| BR3_TS1_TC44 | TC-001457 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (no match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | blocked_verification |

### BR3_TS2 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS2_TC1 | TC-002116 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field Terminal Identifier sent empty → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR3_TS2_TC2 | TC-002120 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field Variable Information Indicator sent empty → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR3_TS2_TC3 | TC-001458 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR3_TS2_TC4 | TC-001459 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC5 | TC-001460 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC6 | TC-001461 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC7 | TC-001462 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC8 | TC-001463 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC9 | TC-001464 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC10 | TC-001465 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC11 | TC-001466 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC12 | TC-001467 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Transaction Link Identifier → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC13 | TC-001468 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Future Transaction Amount → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC14 | TC-001469 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC15 | TC-001470 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contactless Chip @ General Retail · attended POS #1] | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC16 | TC-001471 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contactless Chip @ General Retail · attended POS 'Alternate Routing Fallback Indicator is optional with value' #2] | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC17 | TC-001472 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC18 | TC-001473 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC19 | TC-001474 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR3_TS2_TC20 | TC-001475 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cof = initial → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC21 | TC-001476 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC22 | TC-001477 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR3_TS2_TC23 | TC-001478 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR3_TS2_TC24 | TC-001479 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR3_TS2_TC25 | TC-001480 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC26 | TC-001481 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC27 | TC-001482 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC28 | TC-001483 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC29 | TC-001484 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC30 | TC-001485 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC31 | TC-001486 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC32 | TC-001487 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC33 | TC-001488 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR3_TS2_TC34 | TC-001489 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS2_TC35 | TC-001490 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS2_TC36 | TC-001491 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS2_TC37 | TC-001492 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture on a POS terminal with online pin → approved | pairwise | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC38 | TC-001493 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC39 | TC-001494 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR3_TS2_TC40 | TC-001495 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm) | response_check | 0 | 1: 0 (FLAG) | pending_sme |
| BR3_TS2_TC41 | TC-001496 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS2_TC42 | TC-001497 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 0 | 1: 4 (ASSERT) | pending_sme |
| BR3_TS2_TC43 | TC-001498 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | blocked_verification |
| BR3_TS2_TC44 | TC-001499 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (no match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | blocked_verification |

### BR3_TS3 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS3_TC1 | TC-001500 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR3_TS3_TC2 | TC-001502 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS3_TC3 | TC-001503 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS3_TC4 | TC-001504 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS3_TC5 | TC-001505 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS3_TC6 | TC-001507 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS3_TC7 | TC-001508 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS3_TC8 | TC-001509 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Transaction Link Identifier → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS3_TC9 | TC-001510 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Future Transaction Amount → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS3_TC10 | TC-001516 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR3_TS3_TC11 | TC-001517 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR3_TS3_TC12 | TC-001518 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cof = initial → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS3_TC13 | TC-001519 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS3_TC14 | TC-001520 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR3_TS3_TC15 | TC-001521 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR3_TS3_TC16 | TC-001522 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR3_TS3_TC17 | TC-001523 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS3_TC18 | TC-001524 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | pending_sme |
| BR3_TS3_TC19 | TC-001525 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS3_TC20 | TC-001526 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS3_TC21 | TC-001527 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS3_TC22 | TC-001528 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS3_TC23 | TC-001529 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS3_TC24 | TC-001530 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS3_TC25 | TC-001531 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS3_TC26 | TC-001532 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR3_TS3_TC27 | TC-001533 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS3_TC28 | TC-001534 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS3_TC29 | TC-001535 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS3_TC30 | TC-001538 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR3_TS3_TC31 | TC-001539 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm) | response_check | 0 | 1: 0 (FLAG) | pending_sme |
| BR3_TS3_TC32 | TC-001540 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS3_TC33 | TC-001544 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending Merchant Supplementary Data, issuer returns 01 (New account information available) → issuer_decides | issuer_outcome | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR3_TS3_TC34 | TC-001560 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true, issuer returns A (Address matches, ZIP does not) → issuer_decides | issuer_outcome | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR3_TS3_TC35 | TC-001569 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR3_TS4 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS4_TC1 | TC-001570 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR3_TS4_TC2 | TC-001572 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS4_TC3 | TC-001573 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS4_TC4 | TC-001574 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS4_TC5 | TC-001575 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS4_TC6 | TC-001577 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS4_TC7 | TC-001578 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS4_TC8 | TC-001579 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Transaction Link Identifier → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS4_TC9 | TC-001580 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Future Transaction Amount → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS4_TC10 | TC-001586 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR3_TS4_TC11 | TC-001587 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cof = initial → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS4_TC12 | TC-001588 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS4_TC13 | TC-001589 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR3_TS4_TC14 | TC-001590 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR3_TS4_TC15 | TC-001591 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR3_TS4_TC16 | TC-001592 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS4_TC17 | TC-001593 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS4_TC18 | TC-001594 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS4_TC19 | TC-001595 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS4_TC20 | TC-001596 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS4_TC21 | TC-001597 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS4_TC22 | TC-001598 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS4_TC23 | TC-001599 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR3_TS4_TC24 | TC-001600 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS4_TC25 | TC-001601 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS4_TC26 | TC-001602 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS4_TC27 | TC-001605 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR3_TS4_TC28 | TC-001606 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm) | response_check | 0 | 1: 0 (FLAG) | pending_sme |
| BR3_TS4_TC29 | TC-001607 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR3_TS5 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS5_TC1 | TC-001611 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR3_TS5_TC2 | TC-001613 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS5_TC3 | TC-001614 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS5_TC4 | TC-001615 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS5_TC5 | TC-001616 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS5_TC6 | TC-001618 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS5_TC7 | TC-001619 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS5_TC8 | TC-001620 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Transaction Link Identifier → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS5_TC9 | TC-001621 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Future Transaction Amount → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS5_TC10 | TC-001627 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR3_TS5_TC11 | TC-001628 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cof = initial → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS5_TC12 | TC-001629 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS5_TC13 | TC-001630 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR3_TS5_TC14 | TC-001631 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR3_TS5_TC15 | TC-001632 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR3_TS5_TC16 | TC-001633 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS5_TC17 | TC-001634 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS5_TC18 | TC-001635 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS5_TC19 | TC-001636 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS5_TC20 | TC-001637 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS5_TC21 | TC-001638 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS5_TC22 | TC-001639 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS5_TC23 | TC-001640 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR3_TS5_TC24 | TC-001641 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS5_TC25 | TC-001642 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS5_TC26 | TC-001643 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS5_TC27 | TC-001646 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR3_TS5_TC28 | TC-001647 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm) | response_check | 0 | 1: 0 (FLAG) | pending_sme |
| BR3_TS5_TC29 | TC-001648 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR3_TS6 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS6_TC1 | TC-001652 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR3_TS6_TC2 | TC-001654 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS6_TC3 | TC-001655 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS6_TC4 | TC-001656 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS6_TC5 | TC-001657 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS6_TC6 | TC-001659 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS6_TC7 | TC-001660 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS6_TC8 | TC-001661 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Transaction Link Identifier → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS6_TC9 | TC-001662 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Future Transaction Amount → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS6_TC10 | TC-001668 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR3_TS6_TC11 | TC-001669 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with cof = initial → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS6_TC12 | TC-001670 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS6_TC13 | TC-001671 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR3_TS6_TC14 | TC-001672 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR3_TS6_TC15 | TC-001673 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR3_TS6_TC16 | TC-001674 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS6_TC17 | TC-001675 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS6_TC18 | TC-001676 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS6_TC19 | TC-001677 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS6_TC20 | TC-001678 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS6_TC21 | TC-001679 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS6_TC22 | TC-001680 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS6_TC23 | TC-001681 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR3_TS6_TC24 | TC-001682 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS6_TC25 | TC-001683 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS6_TC26 | TC-001684 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS6_TC27 | TC-001687 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR3_TS6_TC28 | TC-001688 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm) | response_check | 0 | 1: 0 (FLAG) | pending_sme |
| BR3_TS6_TC29 | TC-001689 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR3_TS7 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS7_TC1 | TC-001693 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal (Purchase Reversal with Suspected Fraud Reversal Indicator Information) → approved (to confirm) | happy_path | 0 -> 8 | 1: 0 (FLAG) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS7_TC2 | TC-001694 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR3_TS7_TC3 | TC-001696 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS7_TC4 | TC-001697 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS7_TC5 | TC-001698 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS7_TC6 | TC-001699 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS7_TC7 | TC-001701 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS7_TC8 | TC-001702 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS7_TC9 | TC-001703 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with Transaction Link Identifier → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS7_TC10 | TC-001704 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with Future Transaction Amount → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS7_TC11 | TC-001710 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data (sub-table 01 = I) where its trigger holds → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS7_TC12 | TC-001711 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data (sub-table 01 = Y) where its trigger holds → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS7_TC13 | TC-001712 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data (sub-table 02 = O) where its trigger holds → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS7_TC14 | TC-001713 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR3_TS7_TC15 | TC-001714 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (both mutually exclusive sub-tables sent) → issuer_decides | decision_table | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR3_TS7_TC16 | TC-001715 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS7_TC17 | TC-001716 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvm = online_pin → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR3_TS7_TC18 | TC-001717 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR3_TS7_TC19 | TC-001718 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR3_TS7_TC20 | TC-001719 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with special payment = I → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR3_TS7_TC21 | TC-001720 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with special payment = R → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR3_TS7_TC22 | TC-001721 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS7_TC23 | TC-001722 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS7_TC24 | TC-001723 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS7_TC25 | TC-001724 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS7_TC26 | TC-001725 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS7_TC27 | TC-001726 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS7_TC28 | TC-001727 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS7_TC29 | TC-001728 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR3_TS7_TC30 | TC-001729 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS7_TC31 | TC-001730 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS7_TC32 | TC-001731 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS7_TC33 | TC-001733 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR3_TS7_TC34 | TC-001734 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm) | response_check | 0 | 1: 0 (FLAG) | pending_sme |
| BR3_TS7_TC35 | TC-001735 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR3_TS8 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS8_TC1 | TC-001739 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR3_TS8_TC2 | TC-001741 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR3_TS8_TC3 | TC-001742 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR3_TS8_TC4 | TC-001743 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR3_TS8_TC5 | TC-001744 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR3_TS8_TC6 | TC-001746 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR3_TS8_TC7 | TC-001747 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR3_TS8_TC8 | TC-001748 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Transaction Link Identifier → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR3_TS8_TC9 | TC-001749 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Future Transaction Amount → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR3_TS8_TC10 | TC-001755 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR3_TS8_TC11 | TC-001756 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cof = initial → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR3_TS8_TC12 | TC-001757 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR3_TS8_TC13 | TC-001758 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR3_TS8_TC14 | TC-001759 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvv2 = mismatch → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR3_TS8_TC15 | TC-001760 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvv2 = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR3_TS8_TC16 | TC-001761 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR3_TS8_TC17 | TC-001762 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR3_TS8_TC18 | TC-001763 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR3_TS8_TC19 | TC-001764 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR3_TS8_TC20 | TC-001765 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR3_TS8_TC21 | TC-001766 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR3_TS8_TC22 | TC-001767 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR3_TS8_TC23 | TC-001768 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR3_TS8_TC24 | TC-001769 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR3_TS8_TC25 | TC-001770 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR3_TS8_TC26 | TC-001771 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR3_TS8_TC27 | TC-001772 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR3_TS8_TC28 | TC-001775 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR3_TS8_TC29 | TC-001776 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture sending Merchant Supplementary Data (Merchant Advice Code returned) → approved (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR3_TS8_TC30 | TC-001777 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR3_TS9 BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS9_TC1 | TC-001781 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase → approved (to confirm) | happy_path | 6 | 1: 0 (FLAG) | pending_sme |
| BR3_TS9_TC2 | TC-001782 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal → approved | valid_flow | 6 -> C | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS9_TC3 | TC-001783 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Time-out Reversal → approved | valid_flow | 6 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS9_TC4 | TC-001784 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal → approved | fault_recovery | 6 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS9_TC5 | TC-001785 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal, then Mail/Phone Purchase (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 6 -> Z -> 6 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR3_TS9_TC6 | TC-001786 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> C -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS9_TC7 | TC-001787 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS9_TC8 | TC-001788 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS9_TC9 | TC-001789 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (card issuer declines) → declined (to confirm) | response_check | 6 | 1: 1 (FLAG) | pending_sme |
| BR3_TS9_TC10 | TC-001790 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) | response_check | 6 | 1: 4 (FLAG) | pending_sme |

### BR3_TS10 BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Credential on File (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS10_TC1 | TC-001791 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase → approved (to confirm) | happy_path | 6 | 1: 0 (FLAG) | pending_sme |
| BR3_TS10_TC2 | TC-001792 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal → approved | valid_flow | 6 -> C | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS10_TC3 | TC-001793 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Time-out Reversal → approved | valid_flow | 6 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS10_TC4 | TC-001794 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal → approved | fault_recovery | 6 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS10_TC5 | TC-001795 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal, then Mail/Phone Purchase (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 6 -> Z -> 6 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR3_TS10_TC6 | TC-001796 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> C -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS10_TC7 | TC-001797 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS10_TC8 | TC-001798 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS10_TC9 | TC-001799 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (card issuer declines) → declined (to confirm) | response_check | 6 | 1: 1 (FLAG) | pending_sme |
| BR3_TS10_TC10 | TC-001800 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) | response_check | 6 | 1: 4 (FLAG) | pending_sme |

### BR3_TS11 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS11_TC1 | TC-001801 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR3_TS11_TC2 | TC-001802 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR3_TS11_TC3 | TC-001803 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR3_TS11_TC4 | TC-001804 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS11_TC5 | TC-001805 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR3_TS11_TC6 | TC-001806 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR3_TS11_TC7 | TC-001807 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS11_TC8 | TC-001808 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS11_TC9 | TC-001809 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR3_TS11_TC10 | TC-001810 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR3_TS11_TC11 | TC-001811 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS11_TC12 | TC-001812 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS11_TC13 | TC-001813 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR3_TS11_TC14 | TC-001814 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS11_TC15 | TC-001815 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS11_TC16 | TC-001816 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS11_TC17 | TC-001817 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved | pairwise | 3 | 1: 2 (ASSERT) | pending_sme |
| BR3_TS11_TC18 | TC-001818 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR3_TS11_TC19 | TC-001819 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR3_TS12 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS12_TC1 | TC-002112 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only Required field Account Number omitted → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR3_TS12_TC2 | TC-002118 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only Approval Number contains a character outside its character type (AN) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR3_TS12_TC3 | TC-001820 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR3_TS12_TC4 | TC-001821 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR3_TS12_TC5 | TC-001822 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR3_TS12_TC6 | TC-001823 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS12_TC7 | TC-001824 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR3_TS12_TC8 | TC-001825 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR3_TS12_TC9 | TC-001826 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS12_TC10 | TC-001827 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS12_TC11 | TC-001828 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR3_TS12_TC12 | TC-001829 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR3_TS12_TC13 | TC-001830 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS12_TC14 | TC-001831 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS12_TC15 | TC-001832 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR3_TS12_TC16 | TC-001833 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS12_TC17 | TC-001834 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS12_TC18 | TC-001835 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS12_TC19 | TC-001836 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved | pairwise | 3 | 1: 2 (ASSERT) | pending_sme |
| BR3_TS12_TC20 | TC-001837 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR3_TS12_TC21 | TC-001838 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR3_TS13 BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS13_TC1 | TC-001839 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR3_TS13_TC2 | TC-001840 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR3_TS13_TC3 | TC-001841 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR3_TS13_TC4 | TC-001842 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS13_TC5 | TC-001843 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR3_TS13_TC6 | TC-001844 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR3_TS13_TC7 | TC-001845 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS13_TC8 | TC-001846 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS13_TC9 | TC-001847 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR3_TS13_TC10 | TC-001848 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR3_TS13_TC11 | TC-001849 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR3_TS13_TC12 | TC-001850 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS13_TC13 | TC-001851 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS13_TC14 | TC-001852 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS13_TC15 | TC-001853 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR3_TS13_TC16 | TC-001854 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR3_TS14 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS14_TC1 | TC-001855 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR3_TS14_TC2 | TC-001856 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR3_TS14_TC3 | TC-001857 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR3_TS14_TC4 | TC-001858 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS14_TC5 | TC-001859 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR3_TS14_TC6 | TC-001860 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR3_TS14_TC7 | TC-001861 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS14_TC8 | TC-001862 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS14_TC9 | TC-001863 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR3_TS14_TC10 | TC-001864 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR3_TS14_TC11 | TC-001865 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR3_TS14_TC12 | TC-001866 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS14_TC13 | TC-001867 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS14_TC14 | TC-001868 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS14_TC15 | TC-001869 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR3_TS14_TC16 | TC-001870 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR3_TS15 BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS15_TC1 | TC-001871 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR3_TS15_TC2 | TC-001872 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR3_TS15_TC3 | TC-001873 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR3_TS15_TC4 | TC-001874 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS15_TC5 | TC-001875 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR3_TS15_TC6 | TC-001876 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR3_TS15_TC7 | TC-001877 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS15_TC8 | TC-001878 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS15_TC9 | TC-001879 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR3_TS15_TC10 | TC-001880 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR3_TS15_TC11 | TC-001881 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR3_TS15_TC12 | TC-001882 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS15_TC13 | TC-001883 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS15_TC14 | TC-001884 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS15_TC15 | TC-001885 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR3_TS15_TC16 | TC-001886 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR3_TS16 BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS16_TC1 | TC-001887 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR3_TS16_TC2 | TC-001888 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR3_TS16_TC3 | TC-001889 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR3_TS16_TC4 | TC-001890 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS16_TC5 | TC-001891 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR3_TS16_TC6 | TC-001892 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR3_TS16_TC7 | TC-001893 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS16_TC8 | TC-001894 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS16_TC9 | TC-001895 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR3_TS16_TC10 | TC-001896 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR3_TS16_TC11 | TC-001897 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR3_TS16_TC12 | TC-001898 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS16_TC13 | TC-001899 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS16_TC14 | TC-001900 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS16_TC15 | TC-001901 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR3_TS16_TC16 | TC-001902 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR3_TS17 BUYPASS ATL105 MasterCard Credit Authorization Only – Credential on File (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS17_TC1 | TC-001903 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR3_TS17_TC2 | TC-001904 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR3_TS17_TC3 | TC-001905 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR3_TS17_TC4 | TC-001906 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS17_TC5 | TC-001907 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR3_TS17_TC6 | TC-001908 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR3_TS17_TC7 | TC-001909 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS17_TC8 | TC-001910 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS17_TC9 | TC-001911 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR3_TS17_TC10 | TC-001912 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR3_TS17_TC11 | TC-001913 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR3_TS17_TC12 | TC-001914 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS17_TC13 | TC-001915 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS17_TC14 | TC-001916 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS17_TC15 | TC-001917 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR3_TS17_TC16 | TC-001918 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR3_TS18 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS18_TC1 | TC-001919 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR3_TS18_TC2 | TC-001920 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR3_TS18_TC3 | TC-001921 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR3_TS18_TC4 | TC-001922 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR3_TS18_TC5 | TC-001923 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR3_TS18_TC6 | TC-001924 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR3_TS18_TC7 | TC-001925 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR3_TS18_TC8 | TC-001926 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR3_TS18_TC9 | TC-001927 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR3_TS18_TC10 | TC-001928 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 3 -> 3 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR3_TS18_TC11 | TC-001929 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR3_TS18_TC12 | TC-001930 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR3_TS18_TC13 | TC-001931 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR3_TS18_TC14 | TC-001932 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR3_TS18_TC15 | TC-001933 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR3_TS18_TC16 | TC-001934 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR3_TS19 BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS19_TC1 | TC-001935 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only → approved (to confirm) | happy_path | B | 1: 2 (FLAG) | pending_sme |
| BR3_TS19_TC2 | TC-001936 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only with Currency Code Information → approved | happy_path | B | 1: 2 (ASSERT) | pending_sme |
| BR3_TS19_TC3 | TC-001937 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Cancellation → approved | valid_flow | B -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR3_TS19_TC4 | TC-001938 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase → approved | valid_flow | B -> 6 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS19_TC5 | TC-001939 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | B -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR3_TS19_TC6 | TC-001940 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | B -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS19_TC7 | TC-001941 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase, then Totals Request (totals before/after the flow) → approved | running_total | B -> 6 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS19_TC8 | TC-001942 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | B -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS19_TC9 | TC-001943 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase (card issuer declines) → declined | response_check | B -> 6 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR3_TS19_TC10 | TC-001944 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only (card issuer declines) → declined (to confirm) | response_check | B | 1: 1 (FLAG) | pending_sme |
| BR3_TS19_TC11 | TC-001945 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) | response_check | B | 1: 3 (FLAG) | pending_sme |
| BR3_TS19_TC12 | TC-001946 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |
| BR3_TS19_TC13 | TC-001947 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |
| BR3_TS19_TC14 | TC-001948 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 02 (Magnetic Stripe, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |
| BR3_TS19_TC15 | TC-001949 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 91 (Contactless Magnetic Stripe, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |
| BR3_TS19_TC16 | TC-001950 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 79 (Chip Fallback, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |
| BR3_TS19_TC17 | TC-001951 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 82 (Contactless Mobile Commerce Device, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |

### BR3_TS20 BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Credential on File (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS20_TC1 | TC-001952 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only → approved (to confirm) | happy_path | B | 1: 2 (FLAG) | pending_sme |
| BR3_TS20_TC2 | TC-001953 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only with Currency Code Information → approved | happy_path | B | 1: 2 (ASSERT) | pending_sme |
| BR3_TS20_TC3 | TC-001954 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Cancellation → approved | valid_flow | B -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR3_TS20_TC4 | TC-001955 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase → approved | valid_flow | B -> 6 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS20_TC5 | TC-001956 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | B -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR3_TS20_TC6 | TC-001957 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | B -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS20_TC7 | TC-001958 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase, then Totals Request (totals before/after the flow) → approved | running_total | B -> 6 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS20_TC8 | TC-001959 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | B -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS20_TC9 | TC-001960 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase (card issuer declines) → declined | response_check | B -> 6 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR3_TS20_TC10 | TC-001961 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only (card issuer declines) → declined (to confirm) | response_check | B | 1: 1 (FLAG) | pending_sme |
| BR3_TS20_TC11 | TC-001962 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) | response_check | B | 1: 3 (FLAG) | pending_sme |

### BR3_TS21 BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS21_TC1 | TC-002119 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return Local Date and Local Time one byte over its documented maximum length (10) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR3_TS21_TC2 | TC-001963 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR3_TS21_TC3 | TC-001964 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS21_TC4 | TC-001965 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS21_TC5 | TC-001966 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS21_TC6 | TC-001967 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm) | pairwise | 7 | 1: 0 (FLAG) | pending_sme |
| BR3_TS21_TC7 | TC-001968 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR3_TS22 BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS22_TC1 | TC-002113 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Account Number one byte over its documented maximum length (24) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR3_TS22_TC2 | TC-001969 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR3_TS22_TC3 | TC-001970 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS22_TC4 | TC-001971 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS22_TC5 | TC-001972 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS22_TC6 | TC-001973 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm) | pairwise | 7 | 1: 0 (FLAG) | pending_sme |
| BR3_TS22_TC7 | TC-001974 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR3_TS23 BUYPASS ATL105 MasterCard Credit Merchandise Return – Magnetic Stripe (spec_implied)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS23_TC1 | TC-001975 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR3_TS23_TC2 | TC-001976 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS23_TC3 | TC-001977 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS23_TC4 | TC-001978 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS23_TC5 | TC-001979 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR3_TS24 BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS24_TC1 | TC-001980 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR3_TS24_TC2 | TC-001981 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS24_TC3 | TC-001982 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS24_TC4 | TC-001983 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS24_TC5 | TC-001984 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR3_TS25 BUYPASS ATL105 MasterCard Credit Merchandise Return – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS25_TC1 | TC-002114 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Merchandise Return Required field Prompt Code omitted → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR3_TS25_TC2 | TC-001985 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR3_TS25_TC3 | TC-001986 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS25_TC4 | TC-001987 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS25_TC5 | TC-001988 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS25_TC6 | TC-001989 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR3_TS26 BUYPASS ATL105 MasterCard Credit Merchandise Return – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS26_TC1 | TC-001990 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR3_TS26_TC2 | TC-001991 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS26_TC3 | TC-001992 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS26_TC4 | TC-001993 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS26_TC5 | TC-001994 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR3_TS27 BUYPASS ATL105 MasterCard Credit Merchandise Return – Credential on File (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS27_TC1 | TC-001995 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR3_TS27_TC2 | TC-001996 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS27_TC3 | TC-001997 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS27_TC4 | TC-001998 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS27_TC5 | TC-001999 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR3_TS28 BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS28_TC1 | TC-002000 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR3_TS28_TC2 | TC-002001 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR3_TS28_TC3 | TC-002002 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR3_TS28_TC4 | TC-002003 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR3_TS28_TC5 | TC-002004 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR3_TS29 BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS29_TC1 | TC-002005 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR3_TS29_TC2 | TC-002006 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS29_TC3 | TC-002007 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry on a POS terminal with offline pin → approved | pairwise | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR3_TS29_TC4 | TC-002008 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR3_TS30 BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS30_TC1 | TC-002117 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Terminal Identifier one byte over its documented maximum length (22) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR3_TS30_TC2 | TC-002009 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR3_TS30_TC3 | TC-002010 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS30_TC4 | TC-002011 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry on a POS terminal with offline pin → approved | pairwise | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR3_TS30_TC5 | TC-002012 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR3_TS31 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Magnetic Stripe (spec_implied)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS31_TC1 | TC-002013 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR3_TS31_TC2 | TC-002014 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS31_TC3 | TC-002015 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR3_TS32 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS32_TC1 | TC-002016 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR3_TS32_TC2 | TC-002017 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS32_TC3 | TC-002018 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR3_TS33 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS33_TC1 | TC-002019 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR3_TS33_TC2 | TC-002020 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS33_TC3 | TC-002021 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR3_TS34 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS34_TC1 | TC-002022 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR3_TS34_TC2 | TC-002023 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS34_TC3 | TC-002024 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR3_TS35 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Credential on File (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS35_TC1 | TC-002025 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR3_TS35_TC2 | TC-002026 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR3_TS35_TC3 | TC-002027 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR3_TS36 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS36_TC1 | TC-002028 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR3_TS36_TC2 | TC-002029 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR3_TS36_TC3 | TC-002030 | BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR3_TS161 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS161_TC1 | TC-002031 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture → approved (to confirm) | happy_path | 4 | 1: 0 (FLAG) | pending_sme |
| BR3_TS161_TC2 | TC-002032 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture with Product Code Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS161_TC3 | TC-002033 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture with Purchase Card Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR3_TS161_TC4 | TC-002034 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS161_TC5 | TC-002035 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture (Additional Information Data Segment returned) → approved | response_check | 4 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS161_TC6 | TC-002036 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 4 | 1: 4 (ASSERT) | pending_sme |

### BR3_TS162 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS162_TC1 | TC-002037 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture → approved (to confirm) | happy_path | 4 | 1: 0 (FLAG) | pending_sme |
| BR3_TS162_TC2 | TC-002038 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture with Product Code Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS162_TC3 | TC-002039 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture with Purchase Card Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR3_TS162_TC4 | TC-002040 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS162_TC5 | TC-002041 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture (Additional Information Data Segment returned) → approved | response_check | 4 | 1: 0 (ASSERT) | pending_sme |
| BR3_TS162_TC6 | TC-002042 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 4 | 1: 4 (ASSERT) | pending_sme |

### BR3_TS163 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS163_TC1 | TC-002043 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 4 | 1: 0 (FLAG) | pending_sme |
| BR3_TS163_TC2 | TC-002045 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture with Purchase Card Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR3_TS163_TC3 | TC-002046 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS163_TC4 | TC-002048 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 4 | 1: 4 (ASSERT) | pending_sme |

### BR3_TS164 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS164_TC1 | TC-002049 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 4 | 1: 0 (FLAG) | pending_sme |
| BR3_TS164_TC2 | TC-002051 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture with Purchase Card Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR3_TS164_TC3 | TC-002052 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS164_TC4 | TC-002054 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 4 | 1: 4 (ASSERT) | pending_sme |

### BR3_TS165 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS165_TC1 | TC-002055 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 4 | 1: not stated by the spec (FLAG) | pending_sme |
| BR3_TS165_TC2 | TC-002057 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture with Purchase Card Data Segment sent → approved (support to confirm) | decision_table | 4 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR3_TS165_TC3 | TC-002058 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 4 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR3_TS165_TC4 | TC-002060 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (support to confirm) | response_check | 4 | 1: not stated by the spec (FLAG) | pending_sme |

### BR3_TS166 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS166_TC1 | TC-002061 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only → approved (to confirm) | happy_path | 5 | 1: 2 (FLAG) | pending_sme |
| BR3_TS166_TC2 | TC-002062 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Cancellation → approved | valid_flow | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR3_TS166_TC3 | TC-002063 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS166_TC4 | TC-002064 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 5 -> 4 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR3_TS166_TC5 | TC-002065 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #1] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS166_TC6 | TC-002066 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #1] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS166_TC7 | TC-002067 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 5 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR3_TS166_TC8 | TC-002068 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 5 -> 5 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR3_TS166_TC9 | TC-002069 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #2] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS166_TC10 | TC-002070 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #2] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS166_TC11 | TC-002071 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 5 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |

### BR3_TS167 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS167_TC1 | TC-002072 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only → approved (to confirm) | happy_path | 5 | 1: 2 (FLAG) | pending_sme |
| BR3_TS167_TC2 | TC-002073 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Cancellation → approved | valid_flow | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR3_TS167_TC3 | TC-002074 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS167_TC4 | TC-002075 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 5 -> 4 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR3_TS167_TC5 | TC-002076 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #1] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS167_TC6 | TC-002077 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #1] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS167_TC7 | TC-002078 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 5 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR3_TS167_TC8 | TC-002079 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 5 -> 5 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR3_TS167_TC9 | TC-002080 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #2] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS167_TC10 | TC-002081 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #2] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS167_TC11 | TC-002082 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 5 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |

### BR3_TS168 BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS168_TC1 | TC-002083 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 5 | 1: 2 (FLAG) | pending_sme |
| BR3_TS168_TC2 | TC-002084 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR3_TS168_TC3 | TC-002085 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS168_TC4 | TC-002086 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 5 -> 4 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR3_TS168_TC5 | TC-002087 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS168_TC6 | TC-002088 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS168_TC7 | TC-002089 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 5 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR3_TS168_TC8 | TC-002090 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 5 -> 5 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR3_TS168_TC9 | TC-002091 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 5 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |

### BR3_TS169 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS169_TC1 | TC-002092 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 5 | 1: 2 (FLAG) | pending_sme |
| BR3_TS169_TC2 | TC-002093 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR3_TS169_TC3 | TC-002094 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR3_TS169_TC4 | TC-002095 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 5 -> 4 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR3_TS169_TC5 | TC-002096 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS169_TC6 | TC-002097 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR3_TS169_TC7 | TC-002098 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 5 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR3_TS169_TC8 | TC-002099 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 5 -> 5 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR3_TS169_TC9 | TC-002100 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 5 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |

### BR3_TS170 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS170_TC1 | TC-002101 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm) | happy_path | 5 | 1: not stated by the spec (FLAG) | pending_sme |
| BR3_TS170_TC2 | TC-002102 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 5 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR3_TS170_TC3 | TC-002103 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 5 -> 4 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR3_TS170_TC4 | TC-002104 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 5 -> 4 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR3_TS170_TC5 | TC-002105 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 5 -> 4 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR3_TS170_TC6 | TC-002106 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 5 -> 4 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR3_TS170_TC7 | TC-002107 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm) | valid_flow | 5 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR3_TS170_TC8 | TC-002108 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 5 -> 5 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR3_TS170_TC9 | TC-002109 | BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 5 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |

### BR3_TS171 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS171_TC1 | TC-002110 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT EMV Contact Chip Purchase/Capture on a CAT terminal with offline pin → approved | pairwise | 4 | 1: 0 (ASSERT) | pending_sme |

### BR3_TS172 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR3_TS172_TC1 | TC-002111 | BUYPASS ATL105 MasterCard Credit SAMPLE MCC 5542 CAT EMV Contactless Chip Purchase/Capture on a CAT terminal with offline pin → approved | pairwise | 4 | 1: 0 (ASSERT) | pending_sme |

## Scenarios without test cases

- BR3_TS37 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip
- BR3_TS38 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip
- BR3_TS39 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe
- BR3_TS40 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe
- BR3_TS41 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR3_TS42 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip
- BR3_TS43 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip
- BR3_TS44 BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe
- BR3_TS45 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe
- BR3_TS46 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device
- BR3_TS47 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip
- BR3_TS48 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip
- BR3_TS49 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe
- BR3_TS50 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe
- BR3_TS51 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed
- BR3_TS52 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback
- BR3_TS53 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR3_TS54 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip
- BR3_TS55 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip
- BR3_TS56 BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe
- BR3_TS57 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe
- BR3_TS58 BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed
- BR3_TS59 BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback
- BR3_TS60 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device
- BR3_TS61 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip
- BR3_TS62 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip
- BR3_TS63 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe
- BR3_TS64 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe
- BR3_TS65 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR3_TS66 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip
- BR3_TS67 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip
- BR3_TS68 BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe
- BR3_TS69 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe
- BR3_TS70 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device
- BR3_TS71 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip
- BR3_TS72 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip
- BR3_TS73 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe
- BR3_TS74 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe
- BR3_TS75 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed
- BR3_TS76 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback
- BR3_TS77 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR3_TS78 BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip
- BR3_TS79 BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip
- BR3_TS80 BUYPASS ATL105 MasterCard Credit Merchandise Return – Magnetic Stripe
- BR3_TS81 BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Magnetic Stripe
- BR3_TS82 BUYPASS ATL105 MasterCard Credit Merchandise Return – Manual / Keyed
- BR3_TS83 BUYPASS ATL105 MasterCard Credit Merchandise Return – Chip Fallback
- BR3_TS84 BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Mobile Commerce Device
- BR3_TS85 BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contact Chip
- BR3_TS86 BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contactless Chip
- BR3_TS87 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Magnetic Stripe
- BR3_TS88 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Magnetic Stripe
- BR3_TS89 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Manual / Keyed
- BR3_TS90 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Chip Fallback
- BR3_TS91 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Mobile Commerce Device
- BR3_TS92 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip
- BR3_TS93 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip
- BR3_TS94 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe
- BR3_TS95 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe
- BR3_TS96 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR3_TS97 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip
- BR3_TS98 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip
- BR3_TS99 BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe
- BR3_TS100 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe
- BR3_TS101 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device
- BR3_TS102 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip
- BR3_TS103 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip
- BR3_TS104 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe
- BR3_TS105 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe
- BR3_TS106 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed
- BR3_TS107 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback
- BR3_TS108 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR3_TS109 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip
- BR3_TS110 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip
- BR3_TS111 BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe
- BR3_TS112 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe
- BR3_TS113 BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed
- BR3_TS114 BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback
- BR3_TS115 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device
- BR3_TS116 BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip
- BR3_TS117 BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip
- BR3_TS118 BUYPASS ATL105 MasterCard Credit Merchandise Return – Magnetic Stripe
- BR3_TS119 BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Magnetic Stripe
- BR3_TS120 BUYPASS ATL105 MasterCard Credit Merchandise Return – Manual / Keyed
- BR3_TS121 BUYPASS ATL105 MasterCard Credit Merchandise Return – Chip Fallback
- BR3_TS122 BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Mobile Commerce Device
- BR3_TS123 BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contact Chip
- BR3_TS124 BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contactless Chip
- BR3_TS125 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Magnetic Stripe
- BR3_TS126 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Magnetic Stripe
- BR3_TS127 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Manual / Keyed
- BR3_TS128 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Chip Fallback
- BR3_TS129 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Mobile Commerce Device
- BR3_TS130 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip
- BR3_TS131 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip
- BR3_TS132 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe
- BR3_TS133 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe
- BR3_TS134 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR3_TS135 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip
- BR3_TS136 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip
- BR3_TS137 BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe
- BR3_TS138 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe
- BR3_TS139 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device
- BR3_TS140 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip
- BR3_TS141 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip
- BR3_TS142 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe
- BR3_TS143 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe
- BR3_TS144 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed
- BR3_TS145 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback
- BR3_TS146 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR3_TS147 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip
- BR3_TS148 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip
- BR3_TS149 BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe
- BR3_TS150 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe
- BR3_TS151 BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed
- BR3_TS152 BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback
- BR3_TS153 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device
- BR3_TS154 BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip
- BR3_TS155 BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip
- BR3_TS156 BUYPASS ATL105 MasterCard Credit Merchandise Return – Magnetic Stripe
- BR3_TS157 BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Magnetic Stripe
- BR3_TS158 BUYPASS ATL105 MasterCard Credit Merchandise Return – Manual / Keyed
- BR3_TS159 BUYPASS ATL105 MasterCard Credit Merchandise Return – Chip Fallback
- BR3_TS160 BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Mobile Commerce Device
- BR3_TS173 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe
- BR3_TS174 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe
- BR3_TS175 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR3_TS176 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip
- BR3_TS177 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip
- BR3_TS178 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe
- BR3_TS179 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe
- BR3_TS180 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed
- BR3_TS181 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback
- BR3_TS182 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR3_TS183 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip
- BR3_TS184 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip
- BR3_TS185 BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe
- BR3_TS186 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe
- BR3_TS187 BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed
- BR3_TS188 BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback
- BR3_TS189 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device
- BR3_TS190 BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip
- BR3_TS191 BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip
- BR3_TS192 BUYPASS ATL105 MasterCard Credit Merchandise Return – Magnetic Stripe
- BR3_TS193 BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Magnetic Stripe
- BR3_TS194 BUYPASS ATL105 MasterCard Credit Merchandise Return – Manual / Keyed
- BR3_TS195 BUYPASS ATL105 MasterCard Credit Merchandise Return – Chip Fallback
- BR3_TS196 BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Mobile Commerce Device
- BR3_TS197 BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contact Chip
- BR3_TS198 BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contactless Chip
- BR3_TS199 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Magnetic Stripe
- BR3_TS200 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Magnetic Stripe
- BR3_TS201 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Manual / Keyed
- BR3_TS202 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Chip Fallback
- BR3_TS203 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Mobile Commerce Device
- BR3_TS204 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip
- BR3_TS205 BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip
- BR3_TS206 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe
- BR3_TS207 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe
- BR3_TS208 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed
- BR3_TS209 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback
- BR3_TS210 BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR3_TS211 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip
- BR3_TS212 BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip
- BR3_TS213 BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe
- BR3_TS214 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe
- BR3_TS215 BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed
- BR3_TS216 BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback
- BR3_TS217 BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device
- BR3_TS218 BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip
- BR3_TS219 BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip
- BR3_TS220 BUYPASS ATL105 MasterCard Credit Merchandise Return – Magnetic Stripe
- BR3_TS221 BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Magnetic Stripe
- BR3_TS222 BUYPASS ATL105 MasterCard Credit Merchandise Return – Manual / Keyed
- BR3_TS223 BUYPASS ATL105 MasterCard Credit Merchandise Return – Chip Fallback
- BR3_TS224 BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Mobile Commerce Device
- BR3_TS225 BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contact Chip
- BR3_TS226 BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contactless Chip
- BR3_TS227 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Magnetic Stripe
- BR3_TS228 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Magnetic Stripe
- BR3_TS229 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Manual / Keyed
- BR3_TS230 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Chip Fallback
- BR3_TS231 BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Mobile Commerce Device

## Planned but not generated

- BR3_TS1 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS1 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 116 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS2 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS2 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 117 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS3 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS3 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 91 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS4 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS4 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 120 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS5 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS5 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 122 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS6 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS6 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 121 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS7 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS7 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 117 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS8 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS8 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 120 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS9 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_PURCHASE
- BR3_TS9 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_PURCHASE
- BR3_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 188 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS10 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_PURCHASE
- BR3_TS10 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_PURCHASE
- BR3_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 185 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 179 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 179 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 182 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 182 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 182 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 182 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 181 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 182 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS19 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_AUTH_ONLY
- BR3_TS19 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_AUTH_ONLY
- BR3_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 181 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS20 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_AUTH_ONLY
- BR3_TS20 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_AUTH_ONLY
- BR3_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 184 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS21 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR3_TS21 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR3_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 192 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS22 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR3_TS22 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR3_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 192 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS23 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR3_TS23 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR3_TS23 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS23 : TEMPLATE_NOT_FOR_SCENARIO: 193 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS24 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR3_TS24 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR3_TS24 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS24 : TEMPLATE_NOT_FOR_SCENARIO: 192 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS25 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR3_TS25 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR3_TS25 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS25 : TEMPLATE_NOT_FOR_SCENARIO: 193 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS26 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR3_TS26 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR3_TS26 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS26 : TEMPLATE_NOT_FOR_SCENARIO: 193 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS27 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR3_TS27 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR3_TS27 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS27 : TEMPLATE_NOT_FOR_SCENARIO: 193 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS28 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR3_TS28 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR3_TS28 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS28 : TEMPLATE_NOT_FOR_SCENARIO: 193 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS29 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR3_TS29 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR3_TS29 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS29 : TEMPLATE_NOT_FOR_SCENARIO: 195 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS30 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR3_TS30 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR3_TS30 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS30 : TEMPLATE_NOT_FOR_SCENARIO: 195 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS31 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR3_TS31 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR3_TS31 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS31 : TEMPLATE_NOT_FOR_SCENARIO: 196 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS32 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR3_TS32 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR3_TS32 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS32 : TEMPLATE_NOT_FOR_SCENARIO: 196 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS33 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR3_TS33 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR3_TS33 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS33 : TEMPLATE_NOT_FOR_SCENARIO: 196 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS34 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR3_TS34 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR3_TS34 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS34 : TEMPLATE_NOT_FOR_SCENARIO: 196 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS35 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR3_TS35 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR3_TS35 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS35 : TEMPLATE_NOT_FOR_SCENARIO: 196 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS36 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR3_TS36 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR3_TS36 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS36 : TEMPLATE_NOT_FOR_SCENARIO: 196 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS47 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS47 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS47 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS47 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS48 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS48 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS48 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS48 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS49 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS49 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS49 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS49 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS50 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS50 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS50 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS50 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS51 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS51 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS51 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS51 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS52 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS52 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS52 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS52 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS53 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS53 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS53 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS53 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS54 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS54 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS54 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS54 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS55 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS55 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS55 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS55 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS56 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS56 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS56 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS56 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS57 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS57 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS57 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS57 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS58 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS58 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS58 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS58 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS59 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS59 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS59 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS59 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS60 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS60 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR3_TS60 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS60 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS71 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS71 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS71 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS71 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS72 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS72 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS72 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS72 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS73 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS73 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS73 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS73 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS74 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS74 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS74 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS74 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS75 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS75 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS75 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS75 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS76 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS76 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS76 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS76 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS77 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS77 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS77 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS77 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS78 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS78 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS78 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS78 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS79 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS79 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS79 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS79 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS80 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS80 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS80 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS80 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS81 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS81 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS81 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS81 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS82 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS82 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS82 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS82 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS83 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS83 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS83 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS83 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS84 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS84 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS84 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS84 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS85 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS85 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS85 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS85 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS86 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS86 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS86 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS86 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS87 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS87 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS87 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS87 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS88 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS88 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS88 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS88 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS89 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS89 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS89 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS89 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS90 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS90 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS90 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS90 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS91 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS91 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR3_TS91 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS91 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS140 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS140 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS140 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS140 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS141 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS141 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS141 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS141 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS142 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS142 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS142 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS142 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS143 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS143 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS143 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS143 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS144 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS144 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS144 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS144 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS145 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS145 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS145 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS145 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS146 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS146 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS146 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS146 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS147 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS147 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS147 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS147 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS148 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS148 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS148 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS148 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS149 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS149 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS149 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS149 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS150 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS150 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS150 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS150 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS151 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS151 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS151 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS151 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS152 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS152 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS152 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS152 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS153 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS153 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS153 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS153 : TEMPLATE_NOT_FOR_SCENARIO: 17 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS154 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS154 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS154 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS154 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS155 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS155 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS155 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS155 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS156 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS156 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS156 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS156 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS157 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS157 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS157 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS157 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS158 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS158 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS158 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS158 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS159 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS159 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS159 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS159 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS160 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS160 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR3_TS160 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS160 : TEMPLATE_NOT_FOR_SCENARIO: 19 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS161 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS161 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS161 G-VF-bde6da21d3: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR3_TS161 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS161 : TEMPLATE_NOT_FOR_SCENARIO: 25 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS162 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS162 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS162 G-VF-bde6da21d3: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR3_TS162 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS162 : TEMPLATE_NOT_FOR_SCENARIO: 25 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS163 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS163 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS163 G-VF-bde6da21d3: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR3_TS163 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS163 : TEMPLATE_NOT_FOR_SCENARIO: 25 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS164 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS164 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS164 G-VF-bde6da21d3: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR3_TS164 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS164 : TEMPLATE_NOT_FOR_SCENARIO: 25 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS165 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS165 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS165 G-VF-bde6da21d3: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR3_TS165 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS165 : TEMPLATE_NOT_FOR_SCENARIO: 25 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS166 G-VF-08cf228c6b: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR3_TS166 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS166 : TEMPLATE_NOT_FOR_SCENARIO: 25 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS167 G-VF-08cf228c6b: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR3_TS167 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS167 : TEMPLATE_NOT_FOR_SCENARIO: 25 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS168 G-VF-08cf228c6b: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR3_TS168 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS168 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS169 G-VF-08cf228c6b: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR3_TS169 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS169 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS170 G-VF-08cf228c6b: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR3_TS170 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS170 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS171 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS171 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS171 G-VF-bde6da21d3: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR3_TS171 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS171 : TEMPLATE_NOT_FOR_SCENARIO: 30 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS172 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS172 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS172 G-VF-bde6da21d3: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR3_TS172 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS172 : TEMPLATE_NOT_FOR_SCENARIO: 30 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS173 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS173 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS173 G-VF-bde6da21d3: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR3_TS173 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS173 : TEMPLATE_NOT_FOR_SCENARIO: 31 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS174 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS174 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS174 G-VF-bde6da21d3: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR3_TS174 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS174 : TEMPLATE_NOT_FOR_SCENARIO: 31 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS175 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS175 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR3_TS175 G-VF-bde6da21d3: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR3_TS175 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR3_TS175 : TEMPLATE_NOT_FOR_SCENARIO: 31 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR3_TS37 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS38 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS39 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS40 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS41 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS42 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS43 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS44 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS45 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS46 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS61 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS62 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS63 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS64 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS65 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS66 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS67 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS68 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS69 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS70 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS92 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS93 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS94 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS95 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS96 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS97 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS98 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS99 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS100 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS101 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS102 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS103 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS104 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS105 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS106 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS107 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS108 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS109 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS110 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS111 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS112 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS113 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS114 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS115 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS116 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS117 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS118 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS119 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS120 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS121 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS122 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS123 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS124 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS125 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS126 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS127 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS128 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS129 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS130 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS131 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS132 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS133 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS134 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS135 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS136 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS137 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS138 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS139 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS176 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS177 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS178 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS179 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS180 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS181 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS182 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS183 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS184 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS185 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS186 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS187 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS188 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS189 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS190 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS191 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS192 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS193 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS194 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS195 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS196 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS197 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS198 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS199 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS200 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS201 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS202 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS203 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS204 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS205 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS206 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS207 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS208 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS209 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS210 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS211 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS212 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS213 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS214 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS215 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS216 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS217 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS218 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS219 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS220 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS221 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS222 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS223 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS224 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS225 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS226 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS227 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS228 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS229 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS230 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR3_TS231 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

34 of 34 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (59)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-RETURN-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-RETURN-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@MCC_5542 | S-MCC_5542-01: a leg category is not CAT-allowed (p.83) |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | S-MCC_5542-01: a leg category is not CAT-allowed (p.83) |
| scenario_without_test_cases | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | S-MCC_5542-01: a leg category is not CAT-allowed (p.83) |

## Validation findings

- T3_entry_lifecycle: TC-001526 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001527 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001528 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001529 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001531 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001532 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001532 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001532 step 4: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001533 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001534 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-001761 step 1: required Segment 123 not populated
- T3_entry_lifecycle: TC-001841 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001842 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001843 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001843 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001844 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001844 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001845 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001846 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001847 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001849 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001849 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001850 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001851 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001853 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001976 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001977 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-002033 step 1: required Segment 104 not populated
- T4_required_segment: TC-002039 step 1: required Segment 104 not populated
- T4_required_segment: TC-002045 step 1: required Segment 104 not populated
- T3_entry_lifecycle: TC-002046 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-002051 step 1: required Segment 104 not populated
- T4_required_segment: TC-002057 step 1: required Segment 104 not populated
- T3_entry_lifecycle: TC-002084 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-002085 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-002086 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-002086 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-002087 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-002088 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-002089 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-002091 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-002091 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- no_baseline: scenario TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@MCC_5542 (BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip) has test cases but no positive baseline
- no_baseline: scenario TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@MCC_5542 (BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip) has test cases but no positive baseline
