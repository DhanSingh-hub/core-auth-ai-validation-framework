# Test cases - BR2 BUYPASS ATL105 Visa Credit

Build `full-atl105-d032d40cfc`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 238 |
| Test cases | 666 |
| By status | pending_sme: 635, blocked_verification: 20, blocked_no_test_data: 11 |
| By polarity | Positive: 589, Negative: 77 |
| Verification | PASS: 646, REJECT: 20 |
| Verification level | PASS: 585, REJECT: 20, PASS_WITH_ADVISORIES: 61 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 257, ASSERT: 301, INFER: 108 |
| Scenarios with test cases | 48 / 238 |
| Validation | 53 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 141 |
| alternate_path Alternate path | 10 |
| decision_table Decision table | 87 |
| valid_flow Valid flow | 181 |
| fault_recovery Fault / recovery | 12 |
| idempotency_retry Idempotency / duplicate / retry | 8 |
| running_total Running total / state | 84 |
| response_check Response / oracle check | 105 |
| issuer_outcome Issuer outcome | 2 |
| invalid_transition Invalid state transition | 15 |
| pairwise Interaction (pairwise) | 8 |
| single_rule_broken Single rule broken | 13 |

## BR2 BUYPASS ATL105 Visa Credit


### BR2_TS1 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS1_TC1 | TC-001414 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined | single_rule_broken | EMV Financial Transaction Request | 1 (FLAG) | pending_sme |
| BR2_TS1_TC2 | TC-000666 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR2_TS1_TC3 | TC-000667 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC4 | TC-000668 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC5 | TC-000669 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC6 | TC-000670 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Visa® Trusted Agent Program (TAP) Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC7 | TC-000671 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC8 | TC-000672 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC9 | TC-000673 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC10 | TC-000674 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC11 | TC-000675 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC12 | TC-000676 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Anticipated Amount → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC13 | TC-000677 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Enabler Verification Value → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC14 | TC-000678 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC15 | TC-000679 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contact Chip @ General Retail · attended POS #1] | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC16 | TC-000680 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contact Chip @ General Retail · attended POS 'Alternate Routing Fallback Indicator is optional with value' #2] | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC17 | TC-000681 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC18 | TC-000682 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC19 | TC-000683 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR2_TS1_TC20 | TC-000684 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC21 | TC-000685 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC22 | TC-000686 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR2_TS1_TC23 | TC-000687 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR2_TS1_TC24 | TC-000688 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides | decision_table | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR2_TS1_TC25 | TC-000689 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC26 | TC-000690 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with special payment = I → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR2_TS1_TC27 | TC-000691 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with special payment = R → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR2_TS1_TC28 | TC-000692 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC29 | TC-000693 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC30 | TC-000694 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC31 | TC-000695 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC32 | TC-000696 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC33 | TC-000697 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC34 | TC-000698 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC35 | TC-000699 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR2_TS1_TC36 | TC-000700 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS1_TC37 | TC-000701 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS1_TC38 | TC-000702 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS1_TC39 | TC-000703 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC40 | TC-000704 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR2_TS1_TC41 | TC-000705 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending Merchant Supplementary Data (Agreement ID returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC42 | TC-000706 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending Merchant Supplementary Data (DAF Indicator and Agreement ID returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC43 | TC-000707 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC44 | TC-000708 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Name Verification Service (NVS) Information, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC45 | TC-000709 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 0 | 1: 4 (ASSERT) | pending_sme |
| BR2_TS1_TC46 | TC-000710 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending initiation = M (MCX Reference Number returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS1_TC47 | TC-000711 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | blocked_verification |
| BR2_TS1_TC48 | TC-000712 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (no match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | blocked_verification |

### BR2_TS2 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS2_TC1 | TC-001411 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field Prompt Code sent empty → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR2_TS2_TC2 | TC-000713 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR2_TS2_TC3 | TC-000714 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC4 | TC-000715 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC5 | TC-000716 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC6 | TC-000717 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Visa® Trusted Agent Program (TAP) Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC7 | TC-000718 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC8 | TC-000719 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC9 | TC-000720 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC10 | TC-000721 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC11 | TC-000722 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC12 | TC-000723 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Anticipated Amount → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC13 | TC-000724 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Enabler Verification Value → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC14 | TC-000725 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC15 | TC-000726 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contactless Chip @ General Retail · attended POS #1] | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC16 | TC-000727 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contactless Chip @ General Retail · attended POS 'Alternate Routing Fallback Indicator is optional with value' #2] | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC17 | TC-000728 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC18 | TC-000729 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC19 | TC-000730 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR2_TS2_TC20 | TC-000731 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC21 | TC-000732 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC22 | TC-000733 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR2_TS2_TC23 | TC-000734 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR2_TS2_TC24 | TC-000735 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC25 | TC-000736 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with special payment = I → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR2_TS2_TC26 | TC-000737 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with special payment = R → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR2_TS2_TC27 | TC-000738 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC28 | TC-000739 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC29 | TC-000740 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC30 | TC-000741 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC31 | TC-000742 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC32 | TC-000743 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC33 | TC-000744 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC34 | TC-000745 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR2_TS2_TC35 | TC-000746 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS2_TC36 | TC-000747 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS2_TC37 | TC-000748 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS2_TC38 | TC-000749 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC39 | TC-000750 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR2_TS2_TC40 | TC-000751 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending Merchant Supplementary Data (Agreement ID returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC41 | TC-000752 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending Merchant Supplementary Data (DAF Indicator and Agreement ID returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC42 | TC-000753 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC43 | TC-000754 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Name Verification Service (NVS) Information, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC44 | TC-000755 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 0 | 1: 4 (ASSERT) | pending_sme |
| BR2_TS2_TC45 | TC-000756 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending initiation = M (MCX Reference Number returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS2_TC46 | TC-000757 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | blocked_verification |
| BR2_TS2_TC47 | TC-000758 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (no match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | blocked_verification |

### BR2_TS3 BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS3_TC1 | TC-000759 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR2_TS3_TC2 | TC-000761 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS3_TC3 | TC-000762 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS3_TC4 | TC-000763 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Visa® Trusted Agent Program (TAP) Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS3_TC5 | TC-000764 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS3_TC6 | TC-000765 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS3_TC7 | TC-000767 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS3_TC8 | TC-000768 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS3_TC9 | TC-000769 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Anticipated Amount → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS3_TC10 | TC-000770 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Enabler Verification Value → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS3_TC11 | TC-000776 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR2_TS3_TC12 | TC-000777 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR2_TS3_TC13 | TC-000778 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS3_TC14 | TC-000779 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS3_TC15 | TC-000780 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR2_TS3_TC16 | TC-000781 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR2_TS3_TC17 | TC-000782 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with special payment = I → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR2_TS3_TC18 | TC-000783 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with special payment = R → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR2_TS3_TC19 | TC-000784 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS3_TC20 | TC-000785 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | pending_sme |
| BR2_TS3_TC21 | TC-000786 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS3_TC22 | TC-000787 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS3_TC23 | TC-000788 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS3_TC24 | TC-000789 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS3_TC25 | TC-000790 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS3_TC26 | TC-000791 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS3_TC27 | TC-000792 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS3_TC28 | TC-000793 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR2_TS3_TC29 | TC-000794 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS3_TC30 | TC-000795 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS3_TC31 | TC-000796 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS3_TC32 | TC-000798 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR2_TS3_TC33 | TC-000799 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending Merchant Supplementary Data (Agreement ID returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS3_TC34 | TC-000800 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending Merchant Supplementary Data (DAF Indicator and Agreement ID returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS3_TC35 | TC-000801 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS3_TC36 | TC-000802 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Name Verification Service (NVS) Information, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS3_TC37 | TC-000804 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending initiation = M (MCX Reference Number returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS3_TC38 | TC-000807 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending Merchant Supplementary Data, issuer returns 01 (DAF (Digital Authentication Framework) Indicator) → issuer_decides | issuer_outcome | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR2_TS3_TC39 | TC-000814 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true, issuer returns A (Address matches, ZIP does not) → issuer_decides | issuer_outcome | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR2_TS3_TC40 | TC-000820 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR2_TS4 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS4_TC1 | TC-000821 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR2_TS4_TC2 | TC-000823 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS4_TC3 | TC-000824 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS4_TC4 | TC-000825 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Visa® Trusted Agent Program (TAP) Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS4_TC5 | TC-000826 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS4_TC6 | TC-000827 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS4_TC7 | TC-000829 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS4_TC8 | TC-000830 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS4_TC9 | TC-000831 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Anticipated Amount → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS4_TC10 | TC-000832 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Enabler Verification Value → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS4_TC11 | TC-000838 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR2_TS4_TC12 | TC-000839 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS4_TC13 | TC-000840 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS4_TC14 | TC-000841 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR2_TS4_TC15 | TC-000842 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR2_TS4_TC16 | TC-000843 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with special payment = I → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR2_TS4_TC17 | TC-000844 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with special payment = R → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR2_TS4_TC18 | TC-000845 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS4_TC19 | TC-000846 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS4_TC20 | TC-000847 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS4_TC21 | TC-000848 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS4_TC22 | TC-000849 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS4_TC23 | TC-000850 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS4_TC24 | TC-000851 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS4_TC25 | TC-000852 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR2_TS4_TC26 | TC-000853 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS4_TC27 | TC-000854 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS4_TC28 | TC-000855 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS4_TC29 | TC-000857 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR2_TS4_TC30 | TC-000858 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture sending Merchant Supplementary Data (Agreement ID returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS4_TC31 | TC-000859 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture sending Merchant Supplementary Data (DAF Indicator and Agreement ID returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS4_TC32 | TC-000860 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS4_TC33 | TC-000861 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Name Verification Service (NVS) Information, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS4_TC34 | TC-000863 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture sending initiation = M (MCX Reference Number returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR2_TS5 BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS5_TC1 | TC-000866 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR2_TS5_TC2 | TC-000868 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS5_TC3 | TC-000869 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS5_TC4 | TC-000870 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Visa® Trusted Agent Program (TAP) Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS5_TC5 | TC-000871 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS5_TC6 | TC-000872 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS5_TC7 | TC-000874 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS5_TC8 | TC-000875 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS5_TC9 | TC-000876 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Anticipated Amount → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS5_TC10 | TC-000877 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Enabler Verification Value → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS5_TC11 | TC-000883 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR2_TS5_TC12 | TC-000884 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS5_TC13 | TC-000885 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS5_TC14 | TC-000886 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR2_TS5_TC15 | TC-000887 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR2_TS5_TC16 | TC-000888 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with special payment = I → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR2_TS5_TC17 | TC-000889 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with special payment = R → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR2_TS5_TC18 | TC-000890 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS5_TC19 | TC-000891 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS5_TC20 | TC-000892 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS5_TC21 | TC-000893 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS5_TC22 | TC-000894 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS5_TC23 | TC-000895 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS5_TC24 | TC-000896 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS5_TC25 | TC-000897 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR2_TS5_TC26 | TC-000898 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS5_TC27 | TC-000899 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS5_TC28 | TC-000900 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS5_TC29 | TC-000902 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR2_TS5_TC30 | TC-000903 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture sending Merchant Supplementary Data (Agreement ID returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS5_TC31 | TC-000904 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture sending Merchant Supplementary Data (DAF Indicator and Agreement ID returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS5_TC32 | TC-000905 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS5_TC33 | TC-000906 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture with Name Verification Service (NVS) Information, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS5_TC34 | TC-000908 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture sending initiation = M (MCX Reference Number returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR2_TS6 BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS6_TC1 | TC-001410 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture Required field Prompt Code omitted → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR2_TS6_TC2 | TC-000911 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR2_TS6_TC3 | TC-000913 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS6_TC4 | TC-000914 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS6_TC5 | TC-000915 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Visa® Trusted Agent Program (TAP) Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS6_TC6 | TC-000916 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS6_TC7 | TC-000917 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS6_TC8 | TC-000919 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS6_TC9 | TC-000920 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS6_TC10 | TC-000921 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Anticipated Amount → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS6_TC11 | TC-000922 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Enabler Verification Value → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS6_TC12 | TC-000928 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR2_TS6_TC13 | TC-000929 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS6_TC14 | TC-000930 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS6_TC15 | TC-000931 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR2_TS6_TC16 | TC-000932 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR2_TS6_TC17 | TC-000933 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with special payment = I → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR2_TS6_TC18 | TC-000934 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with special payment = R → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR2_TS6_TC19 | TC-000935 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS6_TC20 | TC-000936 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS6_TC21 | TC-000937 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS6_TC22 | TC-000938 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS6_TC23 | TC-000939 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS6_TC24 | TC-000940 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS6_TC25 | TC-000941 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS6_TC26 | TC-000942 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR2_TS6_TC27 | TC-000943 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS6_TC28 | TC-000944 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS6_TC29 | TC-000945 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS6_TC30 | TC-000947 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR2_TS6_TC31 | TC-000948 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture sending Merchant Supplementary Data (Agreement ID returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS6_TC32 | TC-000949 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture sending Merchant Supplementary Data (DAF Indicator and Agreement ID returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS6_TC33 | TC-000950 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS6_TC34 | TC-000951 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture with Name Verification Service (NVS) Information, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS6_TC35 | TC-000953 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Purchase/Capture sending initiation = M (MCX Reference Number returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR2_TS7 BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS7_TC1 | TC-000956 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR2_TS7_TC2 | TC-000958 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS7_TC3 | TC-000959 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS7_TC4 | TC-000960 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with Visa® Trusted Agent Program (TAP) Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS7_TC5 | TC-000961 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS7_TC6 | TC-000962 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS7_TC7 | TC-000964 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS7_TC8 | TC-000965 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS7_TC9 | TC-000966 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with Anticipated Amount → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS7_TC10 | TC-000967 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with Enabler Verification Value → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS7_TC11 | TC-000973 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data (sub-table 01 = I) where its trigger holds → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS7_TC12 | TC-000974 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data (sub-table 01 = Y) where its trigger holds → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS7_TC13 | TC-000975 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with Real Time Account Updater Request Data (sub-table 02 = O) where its trigger holds → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS7_TC14 | TC-000976 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR2_TS7_TC15 | TC-000977 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture (both mutually exclusive sub-tables sent) → issuer_decides | decision_table | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR2_TS7_TC16 | TC-000978 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS7_TC17 | TC-000979 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS7_TC18 | TC-000980 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvv2 = mismatch → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR2_TS7_TC19 | TC-000981 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with cvv2 = true → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | blocked_verification |
| BR2_TS7_TC20 | TC-000982 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with special payment = I → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR2_TS7_TC21 | TC-000983 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with special payment = R → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR2_TS7_TC22 | TC-000984 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS7_TC23 | TC-000985 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS7_TC24 | TC-000986 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS7_TC25 | TC-000987 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS7_TC26 | TC-000988 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS7_TC27 | TC-000989 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS7_TC28 | TC-000990 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS7_TC29 | TC-000991 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR2_TS7_TC30 | TC-000992 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS7_TC31 | TC-000993 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS7_TC32 | TC-000994 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS7_TC33 | TC-000996 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture (card issuer declines) → declined (to confirm) | response_check | 0 | 1: 1 (FLAG) | pending_sme |
| BR2_TS7_TC34 | TC-000997 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture sending Merchant Supplementary Data (Agreement ID returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS7_TC35 | TC-000998 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture sending Merchant Supplementary Data (DAF Indicator and Agreement ID returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS7_TC36 | TC-000999 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS7_TC37 | TC-001000 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture with Name Verification Service (NVS) Information, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS7_TC38 | TC-001002 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture sending initiation = M (MCX Reference Number returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR2_TS8 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS8_TC1 | TC-001005 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC2 | TC-001007 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC3 | TC-001008 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC4 | TC-001009 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Visa® Trusted Agent Program (TAP) Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC5 | TC-001010 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC6 | TC-001011 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC7 | TC-001013 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC8 | TC-001014 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC9 | TC-001015 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Anticipated Amount → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC10 | TC-001016 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Enabler Verification Value → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC11 | TC-001022 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC12 | TC-001023 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC13 | TC-001024 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC14 | TC-001025 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvv2 = mismatch → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR2_TS8_TC15 | TC-001026 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvv2 = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_verification |
| BR2_TS8_TC16 | TC-001027 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR2_TS8_TC17 | TC-001028 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with special payment = I → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC18 | TC-001029 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with special payment = R → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC19 | TC-001030 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC20 | TC-001031 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC21 | TC-001032 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC22 | TC-001033 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC23 | TC-001034 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC24 | TC-001035 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC25 | TC-001036 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC26 | TC-001037 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC27 | TC-001038 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC28 | TC-001039 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC29 | TC-001040 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC30 | TC-001042 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC31 | TC-001043 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture sending Merchant Supplementary Data (Agreement ID returned) → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC32 | TC-001044 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture sending Merchant Supplementary Data (DAF Indicator and Agreement ID returned) → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC33 | TC-001045 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC34 | TC-001046 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Name Verification Service (NVS) Information, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS8_TC35 | TC-001048 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture sending initiation = M (MCX Reference Number returned) → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR2_TS9 BUYPASS ATL105 Visa Credit Mail/Phone Purchase – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS9_TC1 | TC-001051 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase → approved (to confirm) | happy_path | 6 | 1: 0 (FLAG) | pending_sme |
| BR2_TS9_TC2 | TC-001052 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal → approved | valid_flow | 6 -> C | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS9_TC3 | TC-001053 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Time-out Reversal → approved | valid_flow | 6 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS9_TC4 | TC-001054 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal → approved | fault_recovery | 6 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS9_TC5 | TC-001055 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (no response), then Time-out Reversal, then Mail/Phone Purchase (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 6 -> Z -> 6 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR2_TS9_TC6 | TC-001056 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Mail/Phone Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> C -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS9_TC7 | TC-001057 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS9_TC8 | TC-001058 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS9_TC9 | TC-001059 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase (card issuer declines) → declined (to confirm) | response_check | 6 | 1: 1 (FLAG) | pending_sme |
| BR2_TS9_TC10 | TC-001060 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Purchase sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) | response_check | 6 | 1: 4 (FLAG) | pending_sme |

### BR2_TS10 BUYPASS ATL105 Visa Credit Mail/Phone Purchase – Credential on File (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS10_TC1 | TC-001061 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase → approved (to confirm) | happy_path | 6 | 1: 0 (FLAG) | pending_sme |
| BR2_TS10_TC2 | TC-001062 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal → approved | valid_flow | 6 -> C | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS10_TC3 | TC-001063 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Time-out Reversal → approved | valid_flow | 6 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS10_TC4 | TC-001064 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal → approved | fault_recovery | 6 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS10_TC5 | TC-001065 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (no response), then Time-out Reversal, then Mail/Phone Purchase (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 6 -> Z -> 6 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR2_TS10_TC6 | TC-001066 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Mail/Phone Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> C -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS10_TC7 | TC-001067 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS10_TC8 | TC-001068 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase, then Totals Request (totals before/after the flow) → approved | running_total | 6 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS10_TC9 | TC-001069 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase (card issuer declines) → declined (to confirm) | response_check | 6 | 1: 1 (FLAG) | pending_sme |
| BR2_TS10_TC10 | TC-001070 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Purchase sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) | response_check | 6 | 1: 4 (FLAG) | pending_sme |

### BR2_TS11 BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS11_TC1 | TC-001071 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR2_TS11_TC2 | TC-001072 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR2_TS11_TC3 | TC-001073 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only with Anticipated Completion Amount → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR2_TS11_TC4 | TC-001074 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR2_TS11_TC5 | TC-001075 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS11_TC6 | TC-001076 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR2_TS11_TC7 | TC-001077 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR2_TS11_TC8 | TC-001078 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS11_TC9 | TC-001079 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS11_TC10 | TC-001080 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR2_TS11_TC11 | TC-001081 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR2_TS11_TC12 | TC-001082 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS11_TC13 | TC-001083 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS11_TC14 | TC-001084 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Authorization Only, then Purchase/Capture (authored flow FLOW-ESTIMATED-INCREMENTAL-AUTH) → approved | valid_flow | 3 -> 3 -> 0 | 1: 2 (ASSERT) ; 2: 2 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR2_TS11_TC15 | TC-001085 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR2_TS11_TC16 | TC-001086 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS11_TC17 | TC-001087 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS11_TC18 | TC-001088 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS11_TC19 | TC-001089 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved | pairwise | 3 | 1: 2 (ASSERT) | pending_sme |
| BR2_TS11_TC20 | TC-001090 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR2_TS11_TC21 | TC-001091 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR2_TS12 BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS12_TC1 | TC-001092 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR2_TS12_TC2 | TC-001093 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR2_TS12_TC3 | TC-001094 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only with Anticipated Completion Amount → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR2_TS12_TC4 | TC-001095 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR2_TS12_TC5 | TC-001096 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS12_TC6 | TC-001097 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR2_TS12_TC7 | TC-001098 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR2_TS12_TC8 | TC-001099 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS12_TC9 | TC-001100 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS12_TC10 | TC-001101 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR2_TS12_TC11 | TC-001102 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR2_TS12_TC12 | TC-001103 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS12_TC13 | TC-001104 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS12_TC14 | TC-001105 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Authorization Only, then Purchase/Capture (authored flow FLOW-ESTIMATED-INCREMENTAL-AUTH) → approved | valid_flow | 3 -> 3 -> 0 | 1: 2 (ASSERT) ; 2: 2 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR2_TS12_TC15 | TC-001106 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR2_TS12_TC16 | TC-001107 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS12_TC17 | TC-001108 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS12_TC18 | TC-001109 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS12_TC19 | TC-001110 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved | pairwise | 3 | 1: 2 (ASSERT) | pending_sme |
| BR2_TS12_TC20 | TC-001111 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR2_TS12_TC21 | TC-001112 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR2_TS13 BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS13_TC1 | TC-001113 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR2_TS13_TC2 | TC-001114 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR2_TS13_TC3 | TC-001115 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Authorization Only with Anticipated Completion Amount → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR2_TS13_TC4 | TC-001116 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR2_TS13_TC5 | TC-001117 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS13_TC6 | TC-001118 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR2_TS13_TC7 | TC-001119 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR2_TS13_TC8 | TC-001120 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS13_TC9 | TC-001121 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS13_TC10 | TC-001122 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR2_TS13_TC11 | TC-001123 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR2_TS13_TC12 | TC-001124 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only, then Purchase/Capture (authored flow FLOW-ESTIMATED-INCREMENTAL-AUTH) → approved | valid_flow | 3 -> 3 -> 0 | 1: 2 (ASSERT) ; 2: 2 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR2_TS13_TC13 | TC-001125 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR2_TS13_TC14 | TC-001126 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS13_TC15 | TC-001127 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS13_TC16 | TC-001128 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS13_TC17 | TC-001129 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR2_TS13_TC18 | TC-001130 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR2_TS14 BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS14_TC1 | TC-001131 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR2_TS14_TC2 | TC-001132 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR2_TS14_TC3 | TC-001133 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Anticipated Completion Amount → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR2_TS14_TC4 | TC-001134 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR2_TS14_TC5 | TC-001135 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS14_TC6 | TC-001136 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR2_TS14_TC7 | TC-001137 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR2_TS14_TC8 | TC-001138 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS14_TC9 | TC-001139 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS14_TC10 | TC-001140 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR2_TS14_TC11 | TC-001141 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR2_TS14_TC12 | TC-001142 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only, then Purchase/Capture (authored flow FLOW-ESTIMATED-INCREMENTAL-AUTH) → approved | valid_flow | 3 -> 3 -> 0 | 1: 2 (ASSERT) ; 2: 2 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR2_TS14_TC13 | TC-001143 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR2_TS14_TC14 | TC-001144 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS14_TC15 | TC-001145 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS14_TC16 | TC-001146 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS14_TC17 | TC-001147 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR2_TS14_TC18 | TC-001148 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR2_TS15 BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS15_TC1 | TC-001149 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR2_TS15_TC2 | TC-001150 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR2_TS15_TC3 | TC-001151 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Authorization Only with Anticipated Completion Amount → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR2_TS15_TC4 | TC-001152 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR2_TS15_TC5 | TC-001153 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS15_TC6 | TC-001154 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR2_TS15_TC7 | TC-001155 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR2_TS15_TC8 | TC-001156 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS15_TC9 | TC-001157 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS15_TC10 | TC-001158 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR2_TS15_TC11 | TC-001159 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR2_TS15_TC12 | TC-001160 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Authorization Only, then Purchase/Capture (authored flow FLOW-ESTIMATED-INCREMENTAL-AUTH) → approved | valid_flow | 3 -> 3 -> 0 | 1: 2 (ASSERT) ; 2: 2 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR2_TS15_TC13 | TC-001161 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR2_TS15_TC14 | TC-001162 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS15_TC15 | TC-001163 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS15_TC16 | TC-001164 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS15_TC17 | TC-001165 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR2_TS15_TC18 | TC-001166 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR2_TS16 BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS16_TC1 | TC-001167 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR2_TS16_TC2 | TC-001168 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR2_TS16_TC3 | TC-001169 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Authorization Only with Anticipated Completion Amount → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR2_TS16_TC4 | TC-001170 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR2_TS16_TC5 | TC-001171 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS16_TC6 | TC-001172 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR2_TS16_TC7 | TC-001173 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR2_TS16_TC8 | TC-001174 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS16_TC9 | TC-001175 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS16_TC10 | TC-001176 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR2_TS16_TC11 | TC-001177 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR2_TS16_TC12 | TC-001178 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Authorization Only, then Purchase/Capture (authored flow FLOW-ESTIMATED-INCREMENTAL-AUTH) → approved | valid_flow | 3 -> 3 -> 0 | 1: 2 (ASSERT) ; 2: 2 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR2_TS16_TC13 | TC-001179 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR2_TS16_TC14 | TC-001180 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS16_TC15 | TC-001181 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS16_TC16 | TC-001182 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS16_TC17 | TC-001183 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR2_TS16_TC18 | TC-001184 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR2_TS17 BUYPASS ATL105 Visa Credit Authorization Only – Credential on File (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS17_TC1 | TC-001185 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR2_TS17_TC2 | TC-001186 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR2_TS17_TC3 | TC-001187 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only with Anticipated Completion Amount → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR2_TS17_TC4 | TC-001188 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR2_TS17_TC5 | TC-001189 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS17_TC6 | TC-001190 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR2_TS17_TC7 | TC-001191 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR2_TS17_TC8 | TC-001192 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS17_TC9 | TC-001193 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS17_TC10 | TC-001194 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR2_TS17_TC11 | TC-001195 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR2_TS17_TC12 | TC-001196 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Authorization Only, then Purchase/Capture (authored flow FLOW-ESTIMATED-INCREMENTAL-AUTH) → approved | valid_flow | 3 -> 3 -> 0 | 1: 2 (ASSERT) ; 2: 2 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR2_TS17_TC13 | TC-001197 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR2_TS17_TC14 | TC-001198 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS17_TC15 | TC-001199 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS17_TC16 | TC-001200 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS17_TC17 | TC-001201 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR2_TS17_TC18 | TC-001202 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Authorization Only (card issuer declines) → declined (to confirm) | response_check | 3 | 1: 1 (FLAG) | pending_sme |

### BR2_TS18 BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS18_TC1 | TC-001203 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS18_TC2 | TC-001204 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS18_TC3 | TC-001205 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Anticipated Completion Amount → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS18_TC4 | TC-001206 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR2_TS18_TC5 | TC-001207 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR2_TS18_TC6 | TC-001208 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR2_TS18_TC7 | TC-001209 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR2_TS18_TC8 | TC-001210 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR2_TS18_TC9 | TC-001211 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR2_TS18_TC10 | TC-001212 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR2_TS18_TC11 | TC-001213 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 3 -> 3 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR2_TS18_TC12 | TC-001214 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only, then Purchase/Capture (authored flow FLOW-ESTIMATED-INCREMENTAL-AUTH) → approved (support to confirm) | valid_flow | 3 -> 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR2_TS18_TC13 | TC-001215 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR2_TS18_TC14 | TC-001216 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR2_TS18_TC15 | TC-001217 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR2_TS18_TC16 | TC-001218 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR2_TS18_TC17 | TC-001219 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR2_TS18_TC18 | TC-001220 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR2_TS19 BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS19_TC1 | TC-001221 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only → approved (to confirm) | happy_path | B | 1: 2 (FLAG) | pending_sme |
| BR2_TS19_TC2 | TC-001222 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only with Currency Code Information → approved | happy_path | B | 1: 2 (ASSERT) | pending_sme |
| BR2_TS19_TC3 | TC-001223 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Cancellation → approved | valid_flow | B -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR2_TS19_TC4 | TC-001224 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase → approved | valid_flow | B -> 6 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS19_TC5 | TC-001225 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | B -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR2_TS19_TC6 | TC-001226 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | B -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS19_TC7 | TC-001227 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase, then Totals Request (totals before/after the flow) → approved | running_total | B -> 6 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS19_TC8 | TC-001228 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | B -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS19_TC9 | TC-001229 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only, then Mail/Phone Purchase (card issuer declines) → declined | response_check | B -> 6 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR2_TS19_TC10 | TC-001230 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only (card issuer declines) → declined (to confirm) | response_check | B | 1: 1 (FLAG) | pending_sme |
| BR2_TS19_TC11 | TC-001231 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) | response_check | B | 1: 3 (FLAG) | pending_sme |
| BR2_TS19_TC12 | TC-001232 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |
| BR2_TS19_TC13 | TC-001233 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 07 (EMV Contactless Chip, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |
| BR2_TS19_TC14 | TC-001234 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 02 (Magnetic Stripe, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |
| BR2_TS19_TC15 | TC-001235 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 91 (Contactless Magnetic Stripe, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |
| BR2_TS19_TC16 | TC-001236 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 79 (Chip Fallback, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |
| BR2_TS19_TC17 | TC-001237 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 82 (Contactless Mobile Commerce Device, not supported) → declined (to confirm) | single_rule_broken | B | 1: 1 (FLAG) | pending_sme |

### BR2_TS20 BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Credential on File (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS20_TC1 | TC-001238 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only → approved (to confirm) | happy_path | B | 1: 2 (FLAG) | pending_sme |
| BR2_TS20_TC2 | TC-001239 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only with Currency Code Information → approved | happy_path | B | 1: 2 (ASSERT) | pending_sme |
| BR2_TS20_TC3 | TC-001240 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Cancellation → approved | valid_flow | B -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR2_TS20_TC4 | TC-001241 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase → approved | valid_flow | B -> 6 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS20_TC5 | TC-001242 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | B -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR2_TS20_TC6 | TC-001243 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | B -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS20_TC7 | TC-001244 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase, then Totals Request (totals before/after the flow) → approved | running_total | B -> 6 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS20_TC8 | TC-001245 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | B -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS20_TC9 | TC-001246 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only, then Mail/Phone Purchase (card issuer declines) → declined | response_check | B -> 6 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |
| BR2_TS20_TC10 | TC-001247 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only (card issuer declines) → declined (to confirm) | response_check | B | 1: 1 (FLAG) | pending_sme |
| BR2_TS20_TC11 | TC-001248 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Mail/Phone Authorization Only sending avs = true (AVS or NVS or Both Information returned) → approved (to confirm) | response_check | B | 1: 3 (FLAG) | pending_sme |

### BR2_TS21 BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS21_TC1 | TC-001412 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return EMV Card Sequence Number value not in its documented valid values → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR2_TS21_TC2 | TC-001249 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR2_TS21_TC3 | TC-001250 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS21_TC4 | TC-001251 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS21_TC5 | TC-001252 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS21_TC6 | TC-001253 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm) | pairwise | 7 | 1: 0 (FLAG) | pending_sme |
| BR2_TS21_TC7 | TC-001254 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR2_TS22 BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS22_TC1 | TC-001409 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Account Number sent empty → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR2_TS22_TC2 | TC-001255 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR2_TS22_TC3 | TC-001256 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS22_TC4 | TC-001257 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS22_TC5 | TC-001258 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS22_TC6 | TC-001259 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm) | pairwise | 7 | 1: 0 (FLAG) | pending_sme |
| BR2_TS22_TC7 | TC-001260 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR2_TS23 BUYPASS ATL105 Visa Credit Merchandise Return – Magnetic Stripe (spec_implied)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS23_TC1 | TC-001261 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR2_TS23_TC2 | TC-001262 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS23_TC3 | TC-001263 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS23_TC4 | TC-001264 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS23_TC5 | TC-001265 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR2_TS24 BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS24_TC1 | TC-001266 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR2_TS24_TC2 | TC-001267 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS24_TC3 | TC-001268 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS24_TC4 | TC-001269 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS24_TC5 | TC-001270 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR2_TS25 BUYPASS ATL105 Visa Credit Merchandise Return – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS25_TC1 | TC-001271 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR2_TS25_TC2 | TC-001272 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS25_TC3 | TC-001273 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS25_TC4 | TC-001274 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS25_TC5 | TC-001275 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR2_TS26 BUYPASS ATL105 Visa Credit Merchandise Return – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS26_TC1 | TC-001276 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR2_TS26_TC2 | TC-001277 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS26_TC3 | TC-001278 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS26_TC4 | TC-001279 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS26_TC5 | TC-001280 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR2_TS27 BUYPASS ATL105 Visa Credit Merchandise Return – Credential on File (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS27_TC1 | TC-001281 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR2_TS27_TC2 | TC-001282 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS27_TC3 | TC-001283 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS27_TC4 | TC-001284 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS27_TC5 | TC-001285 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Merchandise Return (card issuer declines) → declined (to confirm) | response_check | 7 | 1: 1 (FLAG) | pending_sme |

### BR2_TS28 BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS28_TC1 | TC-001286 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS28_TC2 | TC-001287 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR2_TS28_TC3 | TC-001288 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR2_TS28_TC4 | TC-001289 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR2_TS28_TC5 | TC-001290 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR2_TS29 BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS29_TC1 | TC-001291 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR2_TS29_TC2 | TC-001292 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS29_TC3 | TC-001293 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry on a POS terminal with offline pin → approved | pairwise | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR2_TS29_TC4 | TC-001294 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR2_TS30 BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS30_TC1 | TC-001413 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Required field Terminal Identifier sent empty → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR2_TS30_TC2 | TC-001295 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR2_TS30_TC3 | TC-001296 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS30_TC4 | TC-001297 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry on a POS terminal with offline pin → approved | pairwise | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR2_TS30_TC5 | TC-001298 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR2_TS31 BUYPASS ATL105 Visa Credit Balance Inquiry – Magnetic Stripe (spec_implied)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS31_TC1 | TC-001299 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR2_TS31_TC2 | TC-001300 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS31_TC3 | TC-001301 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR2_TS32 BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS32_TC1 | TC-001408 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry required Standard Message Data Segment omitted → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR2_TS32_TC2 | TC-001302 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR2_TS32_TC3 | TC-001303 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS32_TC4 | TC-001304 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR2_TS33 BUYPASS ATL105 Visa Credit Balance Inquiry – Manual / Keyed (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS33_TC1 | TC-001305 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR2_TS33_TC2 | TC-001306 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS33_TC3 | TC-001307 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR2_TS34 BUYPASS ATL105 Visa Credit Balance Inquiry – Chip Fallback (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS34_TC1 | TC-001308 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR2_TS34_TC2 | TC-001309 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS34_TC3 | TC-001310 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Chip Fallback Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR2_TS35 BUYPASS ATL105 Visa Credit Balance Inquiry – Credential on File (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS35_TC1 | TC-001311 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR2_TS35_TC2 | TC-001312 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR2_TS35_TC3 | TC-001313 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Balance Inquiry (card issuer declines) → declined | response_check | E | 1: 1 (ASSERT) | pending_sme |

### BR2_TS36 BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS36_TC1 | TC-001314 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS36_TC2 | TC-001315 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR2_TS36_TC3 | TC-001316 | BUYPASS ATL105 Visa Credit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR2_TS161 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS161_TC1 | TC-001317 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture → approved (to confirm) | happy_path | 4 | 1: 0 (FLAG) | pending_sme |
| BR2_TS161_TC2 | TC-001318 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture with Product Code Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS161_TC3 | TC-001319 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture with Purchase Card Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR2_TS161_TC4 | TC-001320 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture with EV Charging Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR2_TS161_TC5 | TC-001321 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS161_TC6 | TC-001322 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture (Additional Information Data Segment returned) → approved | response_check | 4 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS161_TC7 | TC-001323 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 4 | 1: 4 (ASSERT) | pending_sme |

### BR2_TS162 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS162_TC1 | TC-001324 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture → approved (to confirm) | happy_path | 4 | 1: 0 (FLAG) | pending_sme |
| BR2_TS162_TC2 | TC-001325 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture with Product Code Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS162_TC3 | TC-001326 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture with Purchase Card Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR2_TS162_TC4 | TC-001327 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture with EV Charging Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR2_TS162_TC5 | TC-001328 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS162_TC6 | TC-001329 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture (Additional Information Data Segment returned) → approved | response_check | 4 | 1: 0 (ASSERT) | pending_sme |
| BR2_TS162_TC7 | TC-001330 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 4 | 1: 4 (ASSERT) | pending_sme |

### BR2_TS163 BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS163_TC1 | TC-001331 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 4 | 1: 0 (FLAG) | pending_sme |
| BR2_TS163_TC2 | TC-001333 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture with Purchase Card Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR2_TS163_TC3 | TC-001334 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture with EV Charging Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR2_TS163_TC4 | TC-001335 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS163_TC5 | TC-001337 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 4 | 1: 4 (ASSERT) | pending_sme |

### BR2_TS164 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS164_TC1 | TC-001338 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 4 | 1: 0 (FLAG) | pending_sme |
| BR2_TS164_TC2 | TC-001340 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture with Purchase Card Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR2_TS164_TC3 | TC-001341 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture with EV Charging Data Segment sent → approved | decision_table | 4 | 1: 0 (ASSERT) | blocked_no_test_data |
| BR2_TS164_TC4 | TC-001342 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 4 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS164_TC5 | TC-001344 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 4 | 1: 4 (ASSERT) | pending_sme |

### BR2_TS165 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS165_TC1 | TC-001345 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 4 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS165_TC2 | TC-001347 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture with Purchase Card Data Segment sent → approved (support to confirm) | decision_table | 4 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR2_TS165_TC3 | TC-001348 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture with EV Charging Data Segment sent → approved (support to confirm) | decision_table | 4 | 1: not stated by the spec (FLAG) | blocked_no_test_data |
| BR2_TS165_TC4 | TC-001349 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 4 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR2_TS165_TC5 | TC-001351 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (support to confirm) | response_check | 4 | 1: not stated by the spec (FLAG) | pending_sme |

### BR2_TS166 BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS166_TC1 | TC-001352 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only → approved (to confirm) | happy_path | 5 | 1: 2 (FLAG) | pending_sme |
| BR2_TS166_TC2 | TC-001353 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Cancellation → approved | valid_flow | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR2_TS166_TC3 | TC-001354 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS166_TC4 | TC-001355 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 5 -> 4 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR2_TS166_TC5 | TC-001356 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #1] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS166_TC6 | TC-001357 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #1] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS166_TC7 | TC-001358 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 5 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR2_TS166_TC8 | TC-001359 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 5 -> 5 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR2_TS166_TC9 | TC-001360 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #2] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS166_TC10 | TC-001361 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ Petroleum · unattended CAT (fuel machine) #2] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS166_TC11 | TC-001362 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Authorization Only, then Purchase/Capture (authored flow FLOW-ESTIMATED-INCREMENTAL-AUTH) → approved | valid_flow | 5 -> 5 -> 4 | 1: 2 (ASSERT) ; 2: 2 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR2_TS166_TC12 | TC-001363 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 5 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |

### BR2_TS167 BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS167_TC1 | TC-001364 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only → approved (to confirm) | happy_path | 5 | 1: 2 (FLAG) | pending_sme |
| BR2_TS167_TC2 | TC-001365 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Cancellation → approved | valid_flow | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR2_TS167_TC3 | TC-001366 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS167_TC4 | TC-001367 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 5 -> 4 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR2_TS167_TC5 | TC-001368 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #1] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS167_TC6 | TC-001369 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #1] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS167_TC7 | TC-001370 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 5 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR2_TS167_TC8 | TC-001371 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 5 -> 5 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR2_TS167_TC9 | TC-001372 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #2] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS167_TC10 | TC-001373 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ Petroleum · unattended CAT (fuel machine) #2] | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS167_TC11 | TC-001374 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Authorization Only, then Purchase/Capture (authored flow FLOW-ESTIMATED-INCREMENTAL-AUTH) → approved | valid_flow | 5 -> 5 -> 4 | 1: 2 (ASSERT) ; 2: 2 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR2_TS167_TC12 | TC-001375 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 5 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |

### BR2_TS168 BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS168_TC1 | TC-001376 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 5 | 1: 2 (FLAG) | pending_sme |
| BR2_TS168_TC2 | TC-001377 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR2_TS168_TC3 | TC-001378 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS168_TC4 | TC-001379 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 5 -> 4 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR2_TS168_TC5 | TC-001380 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS168_TC6 | TC-001381 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS168_TC7 | TC-001382 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 5 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR2_TS168_TC8 | TC-001383 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 5 -> 5 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR2_TS168_TC9 | TC-001384 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Authorization Only, then Purchase/Capture (authored flow FLOW-ESTIMATED-INCREMENTAL-AUTH) → approved | valid_flow | 5 -> 5 -> 4 | 1: 2 (ASSERT) ; 2: 2 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR2_TS168_TC10 | TC-001385 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 5 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |

### BR2_TS169 BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS169_TC1 | TC-001386 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 5 | 1: 2 (FLAG) | pending_sme |
| BR2_TS169_TC2 | TC-001387 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 5 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR2_TS169_TC3 | TC-001388 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR2_TS169_TC4 | TC-001389 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 5 -> 4 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR2_TS169_TC5 | TC-001390 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS169_TC6 | TC-001391 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 5 -> 4 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR2_TS169_TC7 | TC-001392 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 5 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR2_TS169_TC8 | TC-001393 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 5 -> 5 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR2_TS169_TC9 | TC-001394 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Authorization Only, then Purchase/Capture (authored flow FLOW-ESTIMATED-INCREMENTAL-AUTH) → approved | valid_flow | 5 -> 5 -> 4 | 1: 2 (ASSERT) ; 2: 2 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR2_TS169_TC10 | TC-001395 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 5 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |

### BR2_TS170 BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS170_TC1 | TC-001396 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm) | happy_path | 5 | 1: not stated by the spec (FLAG) | pending_sme |
| BR2_TS170_TC2 | TC-001397 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 5 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR2_TS170_TC3 | TC-001398 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 5 -> 4 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR2_TS170_TC4 | TC-001399 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 5 -> 4 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR2_TS170_TC5 | TC-001400 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 5 -> 4 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR2_TS170_TC6 | TC-001401 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 5 -> 4 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR2_TS170_TC7 | TC-001402 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm) | valid_flow | 5 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR2_TS170_TC8 | TC-001403 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 5 -> 5 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR2_TS170_TC9 | TC-001404 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Authorization Only, then Purchase/Capture (authored flow FLOW-ESTIMATED-INCREMENTAL-AUTH) → approved (support to confirm) | valid_flow | 5 -> 5 -> 4 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR2_TS170_TC10 | TC-001405 | BUYPASS ATL105 Visa Credit SAMPLE Petroleum CAT Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 5 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |

### BR2_TS171 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS171_TC1 | TC-001406 | BUYPASS ATL105 Visa Credit SAMPLE MCC 5542 CAT EMV Contact Chip Purchase/Capture on a CAT terminal with offline pin → approved | pairwise | 4 | 1: 0 (ASSERT) | pending_sme |

### BR2_TS172 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR2_TS172_TC1 | TC-001407 | BUYPASS ATL105 Visa Credit SAMPLE MCC 5542 CAT EMV Contactless Chip Purchase/Capture on a CAT terminal with offline pin → approved | pairwise | 4 | 1: 0 (ASSERT) | pending_sme |

## Scenarios without test cases

- BR2_TS37 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip
- BR2_TS38 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip
- BR2_TS39 BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe
- BR2_TS40 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe
- BR2_TS41 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR2_TS42 BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip
- BR2_TS43 BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip
- BR2_TS44 BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe
- BR2_TS45 BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe
- BR2_TS46 BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device
- BR2_TS47 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip
- BR2_TS48 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip
- BR2_TS49 BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe
- BR2_TS50 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe
- BR2_TS51 BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed
- BR2_TS52 BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback
- BR2_TS53 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR2_TS54 BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip
- BR2_TS55 BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip
- BR2_TS56 BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe
- BR2_TS57 BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe
- BR2_TS58 BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed
- BR2_TS59 BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback
- BR2_TS60 BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device
- BR2_TS61 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip
- BR2_TS62 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip
- BR2_TS63 BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe
- BR2_TS64 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe
- BR2_TS65 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR2_TS66 BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip
- BR2_TS67 BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip
- BR2_TS68 BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe
- BR2_TS69 BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe
- BR2_TS70 BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device
- BR2_TS71 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip
- BR2_TS72 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip
- BR2_TS73 BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe
- BR2_TS74 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe
- BR2_TS75 BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed
- BR2_TS76 BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback
- BR2_TS77 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR2_TS78 BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contact Chip
- BR2_TS79 BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contactless Chip
- BR2_TS80 BUYPASS ATL105 Visa Credit Merchandise Return – Magnetic Stripe
- BR2_TS81 BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Magnetic Stripe
- BR2_TS82 BUYPASS ATL105 Visa Credit Merchandise Return – Manual / Keyed
- BR2_TS83 BUYPASS ATL105 Visa Credit Merchandise Return – Chip Fallback
- BR2_TS84 BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Mobile Commerce Device
- BR2_TS85 BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contact Chip
- BR2_TS86 BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contactless Chip
- BR2_TS87 BUYPASS ATL105 Visa Credit Balance Inquiry – Magnetic Stripe
- BR2_TS88 BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Magnetic Stripe
- BR2_TS89 BUYPASS ATL105 Visa Credit Balance Inquiry – Manual / Keyed
- BR2_TS90 BUYPASS ATL105 Visa Credit Balance Inquiry – Chip Fallback
- BR2_TS91 BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Mobile Commerce Device
- BR2_TS92 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip
- BR2_TS93 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip
- BR2_TS94 BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe
- BR2_TS95 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe
- BR2_TS96 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR2_TS97 BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip
- BR2_TS98 BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip
- BR2_TS99 BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe
- BR2_TS100 BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe
- BR2_TS101 BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device
- BR2_TS102 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip
- BR2_TS103 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip
- BR2_TS104 BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe
- BR2_TS105 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe
- BR2_TS106 BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed
- BR2_TS107 BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback
- BR2_TS108 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR2_TS109 BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip
- BR2_TS110 BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip
- BR2_TS111 BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe
- BR2_TS112 BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe
- BR2_TS113 BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed
- BR2_TS114 BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback
- BR2_TS115 BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device
- BR2_TS116 BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contact Chip
- BR2_TS117 BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contactless Chip
- BR2_TS118 BUYPASS ATL105 Visa Credit Merchandise Return – Magnetic Stripe
- BR2_TS119 BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Magnetic Stripe
- BR2_TS120 BUYPASS ATL105 Visa Credit Merchandise Return – Manual / Keyed
- BR2_TS121 BUYPASS ATL105 Visa Credit Merchandise Return – Chip Fallback
- BR2_TS122 BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Mobile Commerce Device
- BR2_TS123 BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contact Chip
- BR2_TS124 BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contactless Chip
- BR2_TS125 BUYPASS ATL105 Visa Credit Balance Inquiry – Magnetic Stripe
- BR2_TS126 BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Magnetic Stripe
- BR2_TS127 BUYPASS ATL105 Visa Credit Balance Inquiry – Manual / Keyed
- BR2_TS128 BUYPASS ATL105 Visa Credit Balance Inquiry – Chip Fallback
- BR2_TS129 BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Mobile Commerce Device
- BR2_TS130 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip
- BR2_TS131 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip
- BR2_TS132 BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe
- BR2_TS133 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe
- BR2_TS134 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR2_TS135 BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip
- BR2_TS136 BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip
- BR2_TS137 BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe
- BR2_TS138 BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe
- BR2_TS139 BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device
- BR2_TS140 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip
- BR2_TS141 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip
- BR2_TS142 BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe
- BR2_TS143 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe
- BR2_TS144 BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed
- BR2_TS145 BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback
- BR2_TS146 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR2_TS147 BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip
- BR2_TS148 BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip
- BR2_TS149 BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe
- BR2_TS150 BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe
- BR2_TS151 BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed
- BR2_TS152 BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback
- BR2_TS153 BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device
- BR2_TS154 BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contact Chip
- BR2_TS155 BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contactless Chip
- BR2_TS156 BUYPASS ATL105 Visa Credit Merchandise Return – Magnetic Stripe
- BR2_TS157 BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Magnetic Stripe
- BR2_TS158 BUYPASS ATL105 Visa Credit Merchandise Return – Manual / Keyed
- BR2_TS159 BUYPASS ATL105 Visa Credit Merchandise Return – Chip Fallback
- BR2_TS160 BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Mobile Commerce Device
- BR2_TS173 BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe
- BR2_TS174 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe
- BR2_TS175 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR2_TS176 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip
- BR2_TS177 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip
- BR2_TS178 BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe
- BR2_TS179 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe
- BR2_TS180 BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed
- BR2_TS181 BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback
- BR2_TS182 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR2_TS183 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip
- BR2_TS184 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip
- BR2_TS185 BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe
- BR2_TS186 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe
- BR2_TS187 BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed
- BR2_TS188 BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback
- BR2_TS189 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR2_TS190 BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip
- BR2_TS191 BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip
- BR2_TS192 BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe
- BR2_TS193 BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe
- BR2_TS194 BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed
- BR2_TS195 BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback
- BR2_TS196 BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device
- BR2_TS197 BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contact Chip
- BR2_TS198 BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contactless Chip
- BR2_TS199 BUYPASS ATL105 Visa Credit Merchandise Return – Magnetic Stripe
- BR2_TS200 BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Magnetic Stripe
- BR2_TS201 BUYPASS ATL105 Visa Credit Merchandise Return – Manual / Keyed
- BR2_TS202 BUYPASS ATL105 Visa Credit Merchandise Return – Chip Fallback
- BR2_TS203 BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Mobile Commerce Device
- BR2_TS204 BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contact Chip
- BR2_TS205 BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contactless Chip
- BR2_TS206 BUYPASS ATL105 Visa Credit Balance Inquiry – Magnetic Stripe
- BR2_TS207 BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Magnetic Stripe
- BR2_TS208 BUYPASS ATL105 Visa Credit Balance Inquiry – Manual / Keyed
- BR2_TS209 BUYPASS ATL105 Visa Credit Balance Inquiry – Chip Fallback
- BR2_TS210 BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Mobile Commerce Device
- BR2_TS211 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip
- BR2_TS212 BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip
- BR2_TS213 BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe
- BR2_TS214 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe
- BR2_TS215 BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed
- BR2_TS216 BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback
- BR2_TS217 BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device
- BR2_TS218 BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip
- BR2_TS219 BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip
- BR2_TS220 BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe
- BR2_TS221 BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe
- BR2_TS222 BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed
- BR2_TS223 BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback
- BR2_TS224 BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device
- BR2_TS225 BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contact Chip
- BR2_TS226 BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contactless Chip
- BR2_TS227 BUYPASS ATL105 Visa Credit Merchandise Return – Magnetic Stripe
- BR2_TS228 BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Magnetic Stripe
- BR2_TS229 BUYPASS ATL105 Visa Credit Merchandise Return – Manual / Keyed
- BR2_TS230 BUYPASS ATL105 Visa Credit Merchandise Return – Chip Fallback
- BR2_TS231 BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Mobile Commerce Device
- BR2_TS232 BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contact Chip
- BR2_TS233 BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contactless Chip
- BR2_TS234 BUYPASS ATL105 Visa Credit Balance Inquiry – Magnetic Stripe
- BR2_TS235 BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Magnetic Stripe
- BR2_TS236 BUYPASS ATL105 Visa Credit Balance Inquiry – Manual / Keyed
- BR2_TS237 BUYPASS ATL105 Visa Credit Balance Inquiry – Chip Fallback
- BR2_TS238 BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Mobile Commerce Device

## Planned but not generated

- BR2_TS1 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS1 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 105 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS2 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS2 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 107 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS3 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS3 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 90 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS4 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS4 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 110 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS5 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS5 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 111 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS6 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS6 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 110 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS7 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS7 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 108 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS8 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS8 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 109 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS9 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_PURCHASE
- BR2_TS9 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_PURCHASE
- BR2_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 183 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS10 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_PURCHASE
- BR2_TS10 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_PURCHASE
- BR2_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 180 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 172 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 172 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 175 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 175 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 175 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 175 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 174 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 175 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS19 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_AUTH_ONLY
- BR2_TS19 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_AUTH_ONLY
- BR2_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 176 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS20 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_AUTH_ONLY
- BR2_TS20 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not MOTO_AUTH_ONLY
- BR2_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 179 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS21 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR2_TS21 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR2_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 187 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS22 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR2_TS22 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR2_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 187 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS23 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR2_TS23 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR2_TS23 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS23 : TEMPLATE_NOT_FOR_SCENARIO: 188 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS24 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR2_TS24 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR2_TS24 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS24 : TEMPLATE_NOT_FOR_SCENARIO: 187 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS25 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR2_TS25 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR2_TS25 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS25 : TEMPLATE_NOT_FOR_SCENARIO: 188 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS26 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR2_TS26 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR2_TS26 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS26 : TEMPLATE_NOT_FOR_SCENARIO: 188 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS27 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR2_TS27 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR2_TS27 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS27 : TEMPLATE_NOT_FOR_SCENARIO: 188 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS28 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR2_TS28 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR2_TS28 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS28 : TEMPLATE_NOT_FOR_SCENARIO: 188 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS29 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR2_TS29 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR2_TS29 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS29 : TEMPLATE_NOT_FOR_SCENARIO: 190 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS30 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR2_TS30 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR2_TS30 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS30 : TEMPLATE_NOT_FOR_SCENARIO: 190 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS31 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR2_TS31 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR2_TS31 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS31 : TEMPLATE_NOT_FOR_SCENARIO: 191 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS32 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR2_TS32 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR2_TS32 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS32 : TEMPLATE_NOT_FOR_SCENARIO: 191 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS33 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR2_TS33 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR2_TS33 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS33 : TEMPLATE_NOT_FOR_SCENARIO: 191 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS34 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR2_TS34 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR2_TS34 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS34 : TEMPLATE_NOT_FOR_SCENARIO: 191 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS35 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR2_TS35 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR2_TS35 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS35 : TEMPLATE_NOT_FOR_SCENARIO: 191 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS36 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR2_TS36 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR2_TS36 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS36 : TEMPLATE_NOT_FOR_SCENARIO: 191 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS47 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS47 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS47 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS47 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS48 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS48 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS48 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS48 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS49 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS49 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS49 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS49 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS50 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS50 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS50 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS50 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS51 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS51 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS51 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS51 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS52 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS52 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS52 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS52 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS53 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS53 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS53 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS53 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS54 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS54 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS54 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS54 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS55 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS55 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS55 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS55 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS56 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS56 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS56 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS56 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS57 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS57 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS57 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS57 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS58 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS58 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS58 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS58 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS59 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS59 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS59 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS59 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS60 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS60 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED
- BR2_TS60 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS60 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS71 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS71 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS71 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS71 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS72 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS72 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS72 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS72 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS73 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS73 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS73 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS73 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS74 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS74 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS74 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS74 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS75 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS75 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS75 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS75 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS76 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS76 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS76 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS76 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS77 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS77 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS77 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS77 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS78 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS78 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS78 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS78 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS79 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS79 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS79 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS79 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS80 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS80 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS80 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS80 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS81 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS81 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS81 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS81 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS82 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS82 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS82 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS82 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS83 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS83 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS83 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS83 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS84 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS84 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS84 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS84 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS85 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS85 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS85 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS85 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS86 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS86 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS86 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS86 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS87 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS87 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS87 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS87 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS88 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS88 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS88 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS88 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS89 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS89 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS89 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS89 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS90 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS90 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS90 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS90 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS91 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS91 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED
- BR2_TS91 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS91 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS140 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS140 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS140 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS140 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS141 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS141 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS141 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS141 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS142 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS142 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS142 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS142 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS143 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS143 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS143 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS143 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS144 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS144 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS144 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS144 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS145 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS145 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS145 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS145 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS146 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS146 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS146 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS146 : TEMPLATE_NOT_FOR_SCENARIO: 11 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS147 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS147 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS147 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS147 : TEMPLATE_NOT_FOR_SCENARIO: 18 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS148 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS148 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS148 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS148 : TEMPLATE_NOT_FOR_SCENARIO: 18 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS149 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS149 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS149 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS149 : TEMPLATE_NOT_FOR_SCENARIO: 18 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS150 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS150 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS150 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS150 : TEMPLATE_NOT_FOR_SCENARIO: 18 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS151 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS151 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS151 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS151 : TEMPLATE_NOT_FOR_SCENARIO: 18 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS152 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS152 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS152 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS152 : TEMPLATE_NOT_FOR_SCENARIO: 18 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS153 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS153 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS153 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS153 : TEMPLATE_NOT_FOR_SCENARIO: 18 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS154 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS154 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS154 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS154 : TEMPLATE_NOT_FOR_SCENARIO: 20 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS155 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS155 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS155 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS155 : TEMPLATE_NOT_FOR_SCENARIO: 20 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS156 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS156 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS156 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS156 : TEMPLATE_NOT_FOR_SCENARIO: 20 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS157 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS157 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS157 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS157 : TEMPLATE_NOT_FOR_SCENARIO: 20 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS158 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS158 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS158 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS158 : TEMPLATE_NOT_FOR_SCENARIO: 20 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS159 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS159 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS159 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS159 : TEMPLATE_NOT_FOR_SCENARIO: 20 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS160 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS160 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED
- BR2_TS160 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS160 : TEMPLATE_NOT_FOR_SCENARIO: 20 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS161 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS161 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS161 G-VF-bde6da21d3: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR2_TS161 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS161 : TEMPLATE_NOT_FOR_SCENARIO: 25 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS162 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS162 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS162 G-VF-bde6da21d3: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR2_TS162 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS162 : TEMPLATE_NOT_FOR_SCENARIO: 25 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS163 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS163 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS163 G-VF-bde6da21d3: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR2_TS163 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS163 : TEMPLATE_NOT_FOR_SCENARIO: 25 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS164 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS164 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS164 G-VF-bde6da21d3: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR2_TS164 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS164 : TEMPLATE_NOT_FOR_SCENARIO: 25 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS165 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS165 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS165 G-VF-bde6da21d3: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR2_TS165 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS165 : TEMPLATE_NOT_FOR_SCENARIO: 25 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS166 G-VF-08cf228c6b: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR2_TS166 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS166 : TEMPLATE_NOT_FOR_SCENARIO: 25 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS167 G-VF-08cf228c6b: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR2_TS167 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS167 : TEMPLATE_NOT_FOR_SCENARIO: 25 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS168 G-VF-08cf228c6b: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR2_TS168 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS168 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS169 G-VF-08cf228c6b: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR2_TS169 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS169 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS170 G-VF-08cf228c6b: S-PETROLEUM-UNATTENDED-01: a leg category is not CAT-allowed (p.83)
- BR2_TS170 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS170 : TEMPLATE_NOT_FOR_SCENARIO: 27 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS171 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS171 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS171 G-VF-bde6da21d3: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR2_TS171 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS171 : TEMPLATE_NOT_FOR_SCENARIO: 30 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS172 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS172 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS172 G-VF-bde6da21d3: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR2_TS172 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS172 : TEMPLATE_NOT_FOR_SCENARIO: 30 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS173 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS173 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS173 G-VF-bde6da21d3: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR2_TS173 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS173 : TEMPLATE_NOT_FOR_SCENARIO: 31 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS174 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS174 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS174 G-VF-bde6da21d3: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR2_TS174 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS174 : TEMPLATE_NOT_FOR_SCENARIO: 31 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS175 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS175 G-VF-6cb57f6f9e: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR2_TS175 G-VF-bde6da21d3: S-MCC_5542-01: a leg category is not CAT-allowed (p.83)
- BR2_TS175 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS175 : TEMPLATE_NOT_FOR_SCENARIO: 31 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS176 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not MCC_5552
- BR2_TS176 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not MCC_5552
- BR2_TS176 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS176 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS177 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not MCC_5552
- BR2_TS177 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not MCC_5552
- BR2_TS177 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS177 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS178 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not MCC_5552
- BR2_TS178 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not MCC_5552
- BR2_TS178 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS178 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS179 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not MCC_5552
- BR2_TS179 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not MCC_5552
- BR2_TS179 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS179 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS180 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not MCC_5552
- BR2_TS180 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not MCC_5552
- BR2_TS180 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS180 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS181 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not MCC_5552
- BR2_TS181 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not MCC_5552
- BR2_TS181 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS181 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS182 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not MCC_5552
- BR2_TS182 G-VF-6cb57f6f9e: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not MCC_5552
- BR2_TS182 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR2_TS182 : TEMPLATE_NOT_FOR_SCENARIO: 9 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR2_TS37 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS38 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS39 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS40 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS41 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS42 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS43 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS44 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS45 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS46 : deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS61 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS62 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS63 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS64 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS65 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS66 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS67 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS68 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS69 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS70 : deferred_pending_sme: context HOSPITALITY-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS92 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS93 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS94 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS95 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS96 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS97 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS98 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS99 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS100 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS101 : deferred_pending_sme: context SUPERMARKET-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS102 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS103 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS104 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS105 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS106 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS107 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS108 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS109 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS110 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS111 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS112 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS113 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS114 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS115 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS116 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS117 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS118 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS119 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS120 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS121 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS122 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS123 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS124 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS125 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS126 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS127 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS128 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS129 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS130 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS131 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS132 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS133 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS134 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS135 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS136 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS137 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS138 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS139 : deferred_pending_sme: context UTILITIES-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS183 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS184 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS185 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS186 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS187 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS188 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS189 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS190 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS191 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS192 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS193 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS194 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS195 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS196 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS197 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS198 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS199 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS200 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS201 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS202 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS203 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS204 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS205 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS206 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS207 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS208 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS209 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS210 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS211 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS212 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS213 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS214 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS215 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS216 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS217 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS218 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS219 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS220 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS221 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS222 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS223 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS224 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS225 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS226 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS227 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS228 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS229 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS230 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS231 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS232 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS233 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS234 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS235 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS236 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS237 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR2_TS238 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

34 of 34 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (66)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-RETURN-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-RETURN-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@MCC_5542 | S-MCC_5542-01: a leg category is not CAT-allowed (p.83) |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | S-MCC_5542-01: a leg category is not CAT-allowed (p.83) |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | S-MCC_5542-01: a leg category is not CAT-allowed (p.83) |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@MCC_5552 | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not MCC_5552 |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@MCC_5552 | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not MCC_5552 |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@MCC_5552 | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not MCC_5552 |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5552 | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not MCC_5552 |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL@MCC_5552 | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not MCC_5552 |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK@MCC_5552 | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not MCC_5552 |
| scenario_without_test_cases | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@MCC_5552 | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL', 'MCC_5542', 'PETROLEUM-UNATTENDED'], not MCC_5552 |

## Validation findings

- T3_entry_lifecycle: TC-000787 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000788 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000789 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000790 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000792 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000793 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000793 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000793 step 4: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000794 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-000795 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-001027 step 1: required Segment 123 not populated
- T3_entry_lifecycle: TC-001116 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001117 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001118 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001118 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001119 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001119 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001120 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001121 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001122 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001124 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001124 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001125 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001125 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001126 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001127 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001129 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001262 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001263 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-001319 step 1: required Segment 104 not populated
- T4_required_segment: TC-001320 step 1: required Segment 156 not populated
- T4_required_segment: TC-001326 step 1: required Segment 104 not populated
- T4_required_segment: TC-001327 step 1: required Segment 156 not populated
- T4_required_segment: TC-001333 step 1: required Segment 104 not populated
- T4_required_segment: TC-001334 step 1: required Segment 156 not populated
- T3_entry_lifecycle: TC-001335 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-001340 step 1: required Segment 104 not populated
- T4_required_segment: TC-001341 step 1: required Segment 156 not populated
- T4_required_segment: TC-001347 step 1: required Segment 104 not populated
- T4_required_segment: TC-001348 step 1: required Segment 156 not populated
- T3_entry_lifecycle: TC-001377 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001378 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001379 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001379 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001380 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001381 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001382 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001384 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001384 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001385 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-001385 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- no_baseline: scenario TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@MCC_5542 (BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip) has test cases but no positive baseline
- no_baseline: scenario TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@MCC_5542 (BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip) has test cases but no positive baseline
