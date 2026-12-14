# Test cases - BR54 BUYPASS ATL105 Interlink Debit

Build `full-atl105-fae21512b7`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 174 |
| Test cases | 398 |
| By status | pending_sme: 398 |
| By polarity | Positive: 356, Negative: 42 |
| Verification | PASS: 398 |
| Verification level | PASS: 367, PASS_WITH_ADVISORIES: 31 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 248, ASSERT: 106, INFER: 44 |
| Scenarios with test cases | 24 / 174 |
| Validation | 31 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 133 |
| alternate_path Alternate path | 12 |
| decision_table Decision table | 31 |
| valid_flow Valid flow | 88 |
| invalid_transition Invalid state transition | 12 |
| fault_recovery Fault / recovery | 12 |
| idempotency_retry Idempotency / duplicate / retry | 6 |
| running_total Running total / state | 54 |
| response_check Response / oracle check | 34 |
| pairwise Interaction (pairwise) | 6 |
| single_rule_broken Single rule broken | 10 |

## BR54 BUYPASS ATL105 Interlink Debit


### BR54_TS1 BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR54_TS1_TC1 | TC-016151 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined | single_rule_broken | EMV Financial Transaction Request | 1 (FLAG) | pending_sme |
| BR54_TS1_TC2 | TC-015704 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR54_TS1_TC3 | TC-015705 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) [Card Type 012] | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR54_TS1_TC4 | TC-015706 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) [Card Type 013] | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR54_TS1_TC5 | TC-015707 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC6 | TC-015708 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC7 | TC-015709 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC8 | TC-015710 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Market-Specific Data Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC9 | TC-015711 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC10 | TC-015712 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC11 | TC-015713 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC12 | TC-015714 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC13 | TC-015715 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC14 | TC-015716 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC15 | TC-015717 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contact Chip @ General Retail · attended POS 'Alternate Routing Fallback Indicator is optional with value' #1] | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC16 | TC-015718 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contact Chip @ General Retail · attended POS #2] | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC17 | TC-015719 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "13" → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC18 | TC-015720 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC19 | TC-015721 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC20 | TC-015722 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR54_TS1_TC21 | TC-015723 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR54_TS1_TC22 | TC-015724 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC23 | TC-015725 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC24 | TC-015726 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides | decision_table | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR54_TS1_TC25 | TC-015727 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC26 | TC-015728 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC27 | TC-015729 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | pending_sme |
| BR54_TS1_TC28 | TC-015730 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC29 | TC-015731 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC30 | TC-015732 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC31 | TC-015733 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR54_TS1_TC32 | TC-015734 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC33 | TC-015735 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC34 | TC-015736 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 0 -> Z -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS1_TC35 | TC-015737 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC36 | TC-015738 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC37 | TC-015739 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR54_TS1_TC38 | TC-015740 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR54_TS1_TC39 | TC-015741 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR54_TS1_TC40 | TC-015742 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR54_TS1_TC41 | TC-015743 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC42 | TC-015745 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC43 | TC-015746 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 0 | 1: 4 (ASSERT) | pending_sme |
| BR54_TS1_TC44 | TC-015747 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS1_TC45 | TC-015748 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS1_TC46 | TC-015749 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Authorization Only (support to confirm) → outcome awaits SME | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS1_TC47 | TC-015750 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR54_TS2 BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR54_TS2_TC1 | TC-015751 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR54_TS2_TC2 | TC-015752 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) [Card Type 012] | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR54_TS2_TC3 | TC-015753 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) [Card Type 013] | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR54_TS2_TC4 | TC-015754 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC5 | TC-015755 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC6 | TC-015756 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC7 | TC-015757 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Market-Specific Data Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC8 | TC-015758 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC9 | TC-015759 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC10 | TC-015760 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC11 | TC-015761 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC12 | TC-015762 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC13 | TC-015763 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC14 | TC-015764 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contactless Chip @ General Retail · attended POS 'Alternate Routing Fallback Indicator is optional with value' #1] | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC15 | TC-015765 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "10" → approved [Purchase/Capture - EMV Contactless Chip @ General Retail · attended POS #2] | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC16 | TC-015766 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "13" → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC17 | TC-015767 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC18 | TC-015768 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC19 | TC-015769 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR54_TS2_TC20 | TC-015770 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC21 | TC-015771 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC22 | TC-015772 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC23 | TC-015773 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC24 | TC-015774 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC25 | TC-015775 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC26 | TC-015776 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR54_TS2_TC27 | TC-015777 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC28 | TC-015778 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC29 | TC-015779 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 0 -> Z -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS2_TC30 | TC-015780 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC31 | TC-015781 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC32 | TC-015782 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR54_TS2_TC33 | TC-015783 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR54_TS2_TC34 | TC-015784 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR54_TS2_TC35 | TC-015785 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR54_TS2_TC36 | TC-015786 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC37 | TC-015788 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS2_TC38 | TC-015789 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 0 | 1: 4 (ASSERT) | pending_sme |
| BR54_TS2_TC39 | TC-015790 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR54_TS3 BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR54_TS3_TC1 | TC-016145 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture Required field Prompt Code omitted → declined | single_rule_broken | Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR54_TS3_TC2 | TC-015791 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR54_TS3_TC3 | TC-015792 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR54_TS3_TC4 | TC-015793 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR54_TS3_TC5 | TC-015795 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS3_TC6 | TC-015796 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS3_TC7 | TC-015797 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS3_TC8 | TC-015798 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS3_TC9 | TC-015799 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS3_TC10 | TC-015801 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS3_TC11 | TC-015802 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS3_TC12 | TC-015809 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR54_TS3_TC13 | TC-015810 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS3_TC14 | TC-015811 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS3_TC15 | TC-015812 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with track = 1 → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS3_TC16 | TC-015813 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR54_TS3_TC17 | TC-015814 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR54_TS3_TC18 | TC-015815 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR54_TS3_TC19 | TC-015816 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR54_TS3_TC20 | TC-015817 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR54_TS3_TC21 | TC-015818 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 0 -> Z -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS3_TC22 | TC-015819 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR54_TS3_TC23 | TC-015820 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR54_TS3_TC24 | TC-015821 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR54_TS3_TC25 | TC-015822 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR54_TS3_TC26 | TC-015823 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR54_TS3_TC27 | TC-015824 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR54_TS3_TC28 | TC-015827 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR54_TS3_TC29 | TC-015829 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR54_TS4 BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR54_TS4_TC1 | TC-015830 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC2 | TC-015831 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC3 | TC-015832 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC4 | TC-015834 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC5 | TC-015835 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC6 | TC-015836 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC7 | TC-015837 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC8 | TC-015838 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC9 | TC-015840 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC10 | TC-015841 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC11 | TC-015848 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC12 | TC-015849 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC13 | TC-015850 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC14 | TC-015851 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC15 | TC-015852 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC16 | TC-015853 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC17 | TC-015854 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC18 | TC-015855 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC19 | TC-015856 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC20 | TC-015857 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 0 -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC21 | TC-015858 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC22 | TC-015859 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC23 | TC-015860 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC24 | TC-015861 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC25 | TC-015862 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC26 | TC-015863 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC27 | TC-015865 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC28 | TC-015866 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS4_TC29 | TC-015868 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR54_TS5 BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR54_TS5_TC1 | TC-015869 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC2 | TC-015870 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC3 | TC-015871 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC4 | TC-015873 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC5 | TC-015874 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC6 | TC-015875 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC7 | TC-015876 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC8 | TC-015877 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC9 | TC-015879 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC10 | TC-015880 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC11 | TC-015887 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC12 | TC-015888 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC13 | TC-015889 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC14 | TC-015890 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC15 | TC-015891 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC16 | TC-015892 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC17 | TC-015893 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC18 | TC-015894 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC19 | TC-015895 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC20 | TC-015896 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 0 -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC21 | TC-015897 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC22 | TC-015898 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC23 | TC-015899 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC24 | TC-015900 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC25 | TC-015901 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC26 | TC-015902 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC27 | TC-015904 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC28 | TC-015905 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS5_TC29 | TC-015907 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR54_TS6 BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR54_TS6_TC1 | TC-015908 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC2 | TC-015909 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 012] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC3 | TC-015910 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 013] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC4 | TC-015912 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC5 | TC-015913 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Partial Approval Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC6 | TC-015914 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Market-Specific Data Indicator Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC7 | TC-015915 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC8 | TC-015916 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC9 | TC-015918 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC10 | TC-015919 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC11 | TC-015926 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC12 | TC-015927 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC13 | TC-015928 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC14 | TC-015929 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC15 | TC-015930 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC16 | TC-015931 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC17 | TC-015932 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC18 | TC-015933 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC19 | TC-015934 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC20 | TC-015935 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC21 | TC-015936 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 0 -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC22 | TC-015937 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC23 | TC-015938 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC24 | TC-015939 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC25 | TC-015940 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC26 | TC-015941 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC27 | TC-015942 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC28 | TC-015944 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC29 | TC-015945 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS6_TC30 | TC-015947 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR54_TS7 BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR54_TS7_TC1 | TC-016154 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only EMV Chip Data one byte over its documented maximum length → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR54_TS7_TC2 | TC-015948 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR54_TS7_TC3 | TC-015949 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) [Card Type 012] | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR54_TS7_TC4 | TC-015950 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm) [Card Type 013] | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR54_TS7_TC5 | TC-015951 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR54_TS7_TC6 | TC-015952 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only with Enabler Verification Value → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR54_TS7_TC7 | TC-015953 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR54_TS7_TC8 | TC-015954 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR54_TS7_TC9 | TC-015955 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR54_TS7_TC10 | TC-015956 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR54_TS7_TC11 | TC-015957 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR54_TS7_TC12 | TC-015958 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR54_TS7_TC13 | TC-015959 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR54_TS7_TC14 | TC-015960 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR54_TS7_TC15 | TC-015961 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR54_TS7_TC16 | TC-015962 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contact Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR54_TS7_TC17 | TC-015963 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR54_TS7_TC18 | TC-015964 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR54_TS7_TC19 | TC-015965 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR54_TS7_TC20 | TC-015966 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR54_TS7_TC21 | TC-015967 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only on a POS terminal with offline pin → approved | pairwise | 3 | 1: 2 (ASSERT) | pending_sme |
| BR54_TS7_TC22 | TC-015968 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR54_TS8 BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR54_TS8_TC1 | TC-016152 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only Approval Number one byte over its documented maximum length (6) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR54_TS8_TC2 | TC-016144 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only Required field Prompt Code sent empty → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR54_TS8_TC3 | TC-015970 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR54_TS8_TC4 | TC-015971 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) [Card Type 012] | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR54_TS8_TC5 | TC-015972 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only → approved (to confirm) [Card Type 013] | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR54_TS8_TC6 | TC-015973 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR54_TS8_TC7 | TC-015974 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only with Enabler Verification Value → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR54_TS8_TC8 | TC-015975 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR54_TS8_TC9 | TC-015976 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR54_TS8_TC10 | TC-015977 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR54_TS8_TC11 | TC-015978 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR54_TS8_TC12 | TC-015979 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR54_TS8_TC13 | TC-015980 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #1] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR54_TS8_TC14 | TC-015981 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR54_TS8_TC15 | TC-015982 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR54_TS8_TC16 | TC-015983 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR54_TS8_TC17 | TC-015984 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) [Authorization Only - EMV Contactless Chip @ General Retail · attended POS #2] | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR54_TS8_TC18 | TC-015985 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR54_TS8_TC19 | TC-015986 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR54_TS8_TC20 | TC-015987 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR54_TS8_TC21 | TC-015988 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR54_TS8_TC22 | TC-015989 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only on a POS terminal with offline pin → approved | pairwise | 3 | 1: 2 (ASSERT) | pending_sme |
| BR54_TS8_TC23 | TC-015990 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR54_TS9 BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR54_TS9_TC1 | TC-015992 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR54_TS9_TC2 | TC-015993 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR54_TS9_TC3 | TC-015994 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] | happy_path | 3 | 1: 2 (FLAG) | pending_sme |
| BR54_TS9_TC4 | TC-015995 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Currency Code Information → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR54_TS9_TC5 | TC-015996 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only with Enabler Verification Value → approved | happy_path | 3 | 1: 2 (ASSERT) | pending_sme |
| BR54_TS9_TC6 | TC-015997 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation → approved | valid_flow | 3 -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR54_TS9_TC7 | TC-015998 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR54_TS9_TC8 | TC-015999 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> 8 | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: 0 (FLAG) | pending_sme |
| BR54_TS9_TC9 | TC-016000 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) | valid_flow | 3 -> 0 -> Z | 1: 2 (FLAG) ; 2: 0 (FLAG) ; 3: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR54_TS9_TC10 | TC-016001 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR54_TS9_TC11 | TC-016002 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) | valid_flow | 3 -> 0 | 1: 2 (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR54_TS9_TC12 | TC-016003 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved | valid_flow | 3 -> S | 1: F (ASSERT) ; 2: approved (any of 0) (INFER) | pending_sme |
| BR54_TS9_TC13 | TC-016004 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved | valid_flow | 3 -> 3 | 1: F (ASSERT) ; 2: 2 (ASSERT) | pending_sme |
| BR54_TS9_TC14 | TC-016005 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) | invalid_transition | 3 -> S -> S | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: 1 (FLAG) | pending_sme |
| BR54_TS9_TC15 | TC-016006 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> S -> 990 | 1: 2 (ASSERT) ; 2: approved (any of 0) (INFER) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR54_TS9_TC16 | TC-016007 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 0 -> 990 | 1: 2 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR54_TS9_TC17 | TC-016008 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved | running_total | 3 -> 990 | 1: 2 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR54_TS9_TC18 | TC-016009 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined | response_check | 3 -> 0 | 1: 2 (ASSERT) ; 2: 1 (ASSERT) | pending_sme |

### BR54_TS10 BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR54_TS10_TC1 | TC-016011 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS10_TC2 | TC-016012 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 012] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS10_TC3 | TC-016013 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only → approved (to confirm) [Card Type 013] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS10_TC4 | TC-016014 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS10_TC5 | TC-016015 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only with Enabler Verification Value → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS10_TC6 | TC-016016 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS10_TC7 | TC-016017 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS10_TC8 | TC-016018 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS10_TC9 | TC-016019 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS10_TC10 | TC-016020 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS10_TC11 | TC-016021 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS10_TC12 | TC-016022 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS10_TC13 | TC-016023 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 3 -> 3 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS10_TC14 | TC-016024 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS10_TC15 | TC-016025 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS10_TC16 | TC-016026 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS10_TC17 | TC-016027 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS10_TC18 | TC-016028 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS10_TC19 | TC-016029 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR54_TS11 BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR54_TS11_TC1 | TC-016030 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS11_TC2 | TC-016031 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) [Card Type 012] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS11_TC3 | TC-016032 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only → approved (to confirm) [Card Type 013] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS11_TC4 | TC-016033 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS11_TC5 | TC-016034 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only with Enabler Verification Value → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS11_TC6 | TC-016035 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS11_TC7 | TC-016036 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS11_TC8 | TC-016037 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS11_TC9 | TC-016038 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS11_TC10 | TC-016039 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS11_TC11 | TC-016040 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS11_TC12 | TC-016041 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS11_TC13 | TC-016042 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 3 -> 3 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS11_TC14 | TC-016043 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS11_TC15 | TC-016044 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS11_TC16 | TC-016045 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS11_TC17 | TC-016046 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS11_TC18 | TC-016047 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS11_TC19 | TC-016048 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR54_TS12 BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR54_TS12_TC1 | TC-016049 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS12_TC2 | TC-016050 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 012] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS12_TC3 | TC-016051 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only → approved (to confirm) [Card Type 013] (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS12_TC4 | TC-016052 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Currency Code Information → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS12_TC5 | TC-016053 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only with Enabler Verification Value → approved (support to confirm) | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS12_TC6 | TC-016054 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS12_TC7 | TC-016055 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture → approved (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS12_TC8 | TC-016056 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Purchase Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS12_TC9 | TC-016057 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS12_TC10 | TC-016058 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a higher final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS12_TC11 | TC-016059 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (completed for a lower final amount) → approved (to confirm) (support to confirm) | valid_flow | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS12_TC12 | TC-016060 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved (support to confirm) | valid_flow | 3 -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS12_TC13 | TC-016061 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Authorization Only (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 3 -> 3 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS12_TC14 | TC-016062 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation x2 (the second one after the original is already closed) → declined (to confirm) (support to confirm) | invalid_transition | 3 -> S -> S | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS12_TC15 | TC-016063 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Cancellation, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> S -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS12_TC16 | TC-016064 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS12_TC17 | TC-016065 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 3 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS12_TC18 | TC-016066 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only, then Purchase/Capture (card issuer declines) → declined (support to confirm) | response_check | 3 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS12_TC19 | TC-016067 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Authorization Only (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 3 | 1: not stated by the spec (FLAG) | pending_sme |

### BR54_TS13 BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR54_TS13_TC1 | TC-016148 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return EMV Card Sequence Number value not in its documented valid values → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR54_TS13_TC2 | TC-016068 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR54_TS13_TC3 | TC-016069 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) [Card Type 012] | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR54_TS13_TC4 | TC-016070 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) [Card Type 013] | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR54_TS13_TC5 | TC-016071 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR54_TS13_TC6 | TC-016072 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR54_TS13_TC7 | TC-016073 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR54_TS13_TC8 | TC-016074 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm) | pairwise | 7 | 1: 0 (FLAG) | pending_sme |

### BR54_TS14 BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR54_TS14_TC1 | TC-016149 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return EMV Card Sequence Number one byte over its documented maximum length (3) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR54_TS14_TC2 | TC-016076 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR54_TS14_TC3 | TC-016077 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) [Card Type 012] | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR54_TS14_TC4 | TC-016078 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) [Card Type 013] | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR54_TS14_TC5 | TC-016079 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR54_TS14_TC6 | TC-016080 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR54_TS14_TC7 | TC-016081 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR54_TS14_TC8 | TC-016082 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm) | pairwise | 7 | 1: 0 (FLAG) | pending_sme |

### BR54_TS15 BUYPASS ATL105 Interlink Debit Merchandise Return – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR54_TS15_TC1 | TC-016084 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR54_TS15_TC2 | TC-016085 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR54_TS15_TC3 | TC-016086 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR54_TS15_TC4 | TC-016087 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR54_TS15_TC5 | TC-016088 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR54_TS15_TC6 | TC-016089 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR54_TS16 BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR54_TS16_TC1 | TC-016091 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS16_TC2 | TC-016092 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS16_TC3 | TC-016093 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS16_TC4 | TC-016094 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS16_TC5 | TC-016095 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS16_TC6 | TC-016096 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS16_TC7 | TC-016097 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR54_TS17 BUYPASS ATL105 Interlink Debit Merchandise Return – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR54_TS17_TC1 | TC-016098 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS17_TC2 | TC-016099 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS17_TC3 | TC-016100 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS17_TC4 | TC-016101 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS17_TC5 | TC-016102 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS17_TC6 | TC-016103 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS17_TC7 | TC-016104 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR54_TS18 BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR54_TS18_TC1 | TC-016105 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS18_TC2 | TC-016106 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 012] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS18_TC3 | TC-016107 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 013] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS18_TC4 | TC-016108 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS18_TC5 | TC-016109 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR54_TS18_TC6 | TC-016110 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS18_TC7 | TC-016111 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR54_TS19 BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contact Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR54_TS19_TC1 | TC-016147 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry Required field Account Number omitted → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR54_TS19_TC2 | TC-016150 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry Required field Terminal Identifier sent empty → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR54_TS19_TC3 | TC-016112 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR54_TS19_TC4 | TC-016113 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved [Card Type 012] | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR54_TS19_TC5 | TC-016114 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved [Card Type 013] | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR54_TS19_TC6 | TC-016115 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR54_TS19_TC7 | TC-016116 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contact Chip Balance Inquiry on a POS terminal with offline pin → approved | pairwise | E | 1: approved (any of 0) (INFER) | pending_sme |

### BR54_TS20 BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contactless Chip (valid)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR54_TS20_TC1 | TC-016153 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry Local Date and Local Time one byte over its documented maximum length (10) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR54_TS20_TC2 | TC-016118 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR54_TS20_TC3 | TC-016119 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved [Card Type 012] | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR54_TS20_TC4 | TC-016120 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry → approved [Card Type 013] | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR54_TS20_TC5 | TC-016121 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR54_TS20_TC6 | TC-016122 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS EMV Contactless Chip Balance Inquiry on a POS terminal with offline pin → approved | pairwise | E | 1: approved (any of 0) (INFER) | pending_sme |

### BR54_TS21 BUYPASS ATL105 Interlink Debit Balance Inquiry – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR54_TS21_TC1 | TC-016124 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR54_TS21_TC2 | TC-016125 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 012] | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR54_TS21_TC3 | TC-016126 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 013] | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR54_TS21_TC4 | TC-016127 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR54_TS22 BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR54_TS22_TC1 | TC-016129 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS22_TC2 | TC-016130 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 012] (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS22_TC3 | TC-016131 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 013] (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS22_TC4 | TC-016132 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS22_TC5 | TC-016133 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR54_TS23 BUYPASS ATL105 Interlink Debit Balance Inquiry – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR54_TS23_TC1 | TC-016134 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS23_TC2 | TC-016135 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved [Card Type 012] (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS23_TC3 | TC-016136 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Balance Inquiry → approved [Card Type 013] (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS23_TC4 | TC-016137 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS23_TC5 | TC-016138 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Chip Fallback Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR54_TS24 BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR54_TS24_TC1 | TC-016139 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS24_TC2 | TC-016140 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 012] (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS24_TC3 | TC-016141 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 013] (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR54_TS24_TC4 | TC-016142 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR54_TS24_TC5 | TC-016143 | BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

## Scenarios without test cases

- BR54_TS25 BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip
- BR54_TS26 BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip
- BR54_TS27 BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe
- BR54_TS28 BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe
- BR54_TS29 BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback
- BR54_TS30 BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR54_TS31 BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip
- BR54_TS32 BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip
- BR54_TS33 BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe
- BR54_TS34 BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe
- BR54_TS35 BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback
- BR54_TS36 BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device
- BR54_TS37 BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip
- BR54_TS38 BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip
- BR54_TS39 BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe
- BR54_TS40 BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe
- BR54_TS41 BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback
- BR54_TS42 BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR54_TS43 BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contact Chip
- BR54_TS44 BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contactless Chip
- BR54_TS45 BUYPASS ATL105 Interlink Debit Merchandise Return – Magnetic Stripe
- BR54_TS46 BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Magnetic Stripe
- BR54_TS47 BUYPASS ATL105 Interlink Debit Merchandise Return – Chip Fallback
- BR54_TS48 BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Mobile Commerce Device
- BR54_TS49 BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contact Chip
- BR54_TS50 BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contactless Chip
- BR54_TS51 BUYPASS ATL105 Interlink Debit Balance Inquiry – Magnetic Stripe
- BR54_TS52 BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Magnetic Stripe
- BR54_TS53 BUYPASS ATL105 Interlink Debit Balance Inquiry – Chip Fallback
- BR54_TS54 BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Mobile Commerce Device
- BR54_TS55 BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip
- BR54_TS56 BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip
- BR54_TS57 BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe
- BR54_TS58 BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe
- BR54_TS59 BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback
- BR54_TS60 BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR54_TS61 BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip
- BR54_TS62 BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip
- BR54_TS63 BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe
- BR54_TS64 BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe
- BR54_TS65 BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback
- BR54_TS66 BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device
- BR54_TS67 BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contact Chip
- BR54_TS68 BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contactless Chip
- BR54_TS69 BUYPASS ATL105 Interlink Debit Merchandise Return – Magnetic Stripe
- BR54_TS70 BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Magnetic Stripe
- BR54_TS71 BUYPASS ATL105 Interlink Debit Merchandise Return – Chip Fallback
- BR54_TS72 BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Mobile Commerce Device
- BR54_TS73 BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contact Chip
- BR54_TS74 BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contactless Chip
- BR54_TS75 BUYPASS ATL105 Interlink Debit Balance Inquiry – Magnetic Stripe
- BR54_TS76 BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Magnetic Stripe
- BR54_TS77 BUYPASS ATL105 Interlink Debit Balance Inquiry – Chip Fallback
- BR54_TS78 BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Mobile Commerce Device
- BR54_TS79 BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip
- BR54_TS80 BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip
- BR54_TS81 BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe
- BR54_TS82 BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe
- BR54_TS83 BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback
- BR54_TS84 BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR54_TS85 BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip
- BR54_TS86 BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip
- BR54_TS87 BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe
- BR54_TS88 BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe
- BR54_TS89 BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback
- BR54_TS90 BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device
- BR54_TS91 BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contact Chip
- BR54_TS92 BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contactless Chip
- BR54_TS93 BUYPASS ATL105 Interlink Debit Merchandise Return – Magnetic Stripe
- BR54_TS94 BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Magnetic Stripe
- BR54_TS95 BUYPASS ATL105 Interlink Debit Merchandise Return – Chip Fallback
- BR54_TS96 BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Mobile Commerce Device
- BR54_TS97 BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contact Chip
- BR54_TS98 BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contactless Chip
- BR54_TS99 BUYPASS ATL105 Interlink Debit Balance Inquiry – Magnetic Stripe
- BR54_TS100 BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Magnetic Stripe
- BR54_TS101 BUYPASS ATL105 Interlink Debit Balance Inquiry – Chip Fallback
- BR54_TS102 BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Mobile Commerce Device
- BR54_TS103 BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip
- BR54_TS104 BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip
- BR54_TS105 BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe
- BR54_TS106 BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe
- BR54_TS107 BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback
- BR54_TS108 BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR54_TS109 BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip
- BR54_TS110 BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip
- BR54_TS111 BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe
- BR54_TS112 BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe
- BR54_TS113 BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback
- BR54_TS114 BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device
- BR54_TS115 BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contact Chip
- BR54_TS116 BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contactless Chip
- BR54_TS117 BUYPASS ATL105 Interlink Debit Merchandise Return – Magnetic Stripe
- BR54_TS118 BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Magnetic Stripe
- BR54_TS119 BUYPASS ATL105 Interlink Debit Merchandise Return – Chip Fallback
- BR54_TS120 BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Mobile Commerce Device
- BR54_TS121 BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip
- BR54_TS122 BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip
- BR54_TS123 BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe
- BR54_TS124 BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe
- BR54_TS125 BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback
- BR54_TS126 BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR54_TS127 BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip
- BR54_TS128 BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip
- BR54_TS129 BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe
- BR54_TS130 BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe
- BR54_TS131 BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback
- BR54_TS132 BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR54_TS133 BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip
- BR54_TS134 BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip
- BR54_TS135 BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe
- BR54_TS136 BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe
- BR54_TS137 BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback
- BR54_TS138 BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device
- BR54_TS139 BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contact Chip
- BR54_TS140 BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contactless Chip
- BR54_TS141 BUYPASS ATL105 Interlink Debit Merchandise Return – Magnetic Stripe
- BR54_TS142 BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Magnetic Stripe
- BR54_TS143 BUYPASS ATL105 Interlink Debit Merchandise Return – Chip Fallback
- BR54_TS144 BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Mobile Commerce Device
- BR54_TS145 BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contact Chip
- BR54_TS146 BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contactless Chip
- BR54_TS147 BUYPASS ATL105 Interlink Debit Balance Inquiry – Magnetic Stripe
- BR54_TS148 BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Magnetic Stripe
- BR54_TS149 BUYPASS ATL105 Interlink Debit Balance Inquiry – Chip Fallback
- BR54_TS150 BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Mobile Commerce Device
- BR54_TS151 BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contact Chip
- BR54_TS152 BUYPASS ATL105 Interlink Debit Purchase/Capture – EMV Contactless Chip
- BR54_TS153 BUYPASS ATL105 Interlink Debit Purchase/Capture – Magnetic Stripe
- BR54_TS154 BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Magnetic Stripe
- BR54_TS155 BUYPASS ATL105 Interlink Debit Purchase/Capture – Chip Fallback
- BR54_TS156 BUYPASS ATL105 Interlink Debit Purchase/Capture – Contactless Mobile Commerce Device
- BR54_TS157 BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contact Chip
- BR54_TS158 BUYPASS ATL105 Interlink Debit Authorization Only – EMV Contactless Chip
- BR54_TS159 BUYPASS ATL105 Interlink Debit Authorization Only – Magnetic Stripe
- BR54_TS160 BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Magnetic Stripe
- BR54_TS161 BUYPASS ATL105 Interlink Debit Authorization Only – Chip Fallback
- BR54_TS162 BUYPASS ATL105 Interlink Debit Authorization Only – Contactless Mobile Commerce Device
- BR54_TS163 BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contact Chip
- BR54_TS164 BUYPASS ATL105 Interlink Debit Merchandise Return – EMV Contactless Chip
- BR54_TS165 BUYPASS ATL105 Interlink Debit Merchandise Return – Magnetic Stripe
- BR54_TS166 BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Magnetic Stripe
- BR54_TS167 BUYPASS ATL105 Interlink Debit Merchandise Return – Chip Fallback
- BR54_TS168 BUYPASS ATL105 Interlink Debit Merchandise Return – Contactless Mobile Commerce Device
- BR54_TS169 BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contact Chip
- BR54_TS170 BUYPASS ATL105 Interlink Debit Balance Inquiry – EMV Contactless Chip
- BR54_TS171 BUYPASS ATL105 Interlink Debit Balance Inquiry – Magnetic Stripe
- BR54_TS172 BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Magnetic Stripe
- BR54_TS173 BUYPASS ATL105 Interlink Debit Balance Inquiry – Chip Fallback
- BR54_TS174 BUYPASS ATL105 Interlink Debit Balance Inquiry – Contactless Mobile Commerce Device

## Planned but not generated

- BR54_TS1 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR54_TS1 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR54_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 42 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS2 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR54_TS2 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR54_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 49 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS3 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR54_TS3 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR54_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 52 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS4 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR54_TS4 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR54_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 52 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS5 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR54_TS5 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR54_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 52 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS6 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR54_TS6 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not PURCHASE
- BR54_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 51 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 105 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 105 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 108 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 108 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 108 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 108 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS13 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR54_TS13 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR54_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 117 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS14 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR54_TS14 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR54_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 118 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS15 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR54_TS15 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR54_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 119 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS16 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR54_TS16 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR54_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 119 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS17 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR54_TS17 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR54_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 119 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS18 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR54_TS18 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not RETURN
- BR54_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 119 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS19 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR54_TS19 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR54_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 121 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS20 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR54_TS20 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR54_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 121 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS21 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR54_TS21 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR54_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 122 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS22 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR54_TS22 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR54_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 122 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS23 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR54_TS23 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR54_TS23 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS23 : TEMPLATE_NOT_FOR_SCENARIO: 122 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS24 G-VF-08cf228c6b: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR54_TS24 G-VF-79c0bbb5c4: TEMPLATE_NOT_FOR_SCENARIO: the template starts with ['AUTH_ONLY'], not BALANCE_INQUIRY
- BR54_TS24 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS24 : TEMPLATE_NOT_FOR_SCENARIO: 122 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS25 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR54_TS25 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR54_TS25 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS25 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS26 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR54_TS26 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR54_TS26 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS26 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS27 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR54_TS27 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR54_TS27 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS27 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS28 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR54_TS28 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR54_TS28 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS28 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS29 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR54_TS29 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR54_TS29 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS29 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS30 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR54_TS30 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR54_TS30 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS30 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS31 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR54_TS31 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR54_TS31 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS31 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS32 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR54_TS32 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR54_TS32 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS32 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS33 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR54_TS33 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR54_TS33 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS33 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS34 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR54_TS34 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR54_TS34 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS34 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS35 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR54_TS35 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR54_TS35 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS35 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS36 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR54_TS36 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED
- BR54_TS36 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS36 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS37 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS37 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS37 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS37 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS38 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS38 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS38 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS38 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS39 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS39 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS39 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS39 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS40 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS40 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS40 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS40 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS41 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS41 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS41 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS41 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS42 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS42 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS42 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS42 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS43 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS43 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS43 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS43 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS44 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS44 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS44 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS44 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS45 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS45 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS45 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS45 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS46 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS46 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS46 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS46 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS47 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS47 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS47 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS47 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS48 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS48 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS48 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS48 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS49 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS49 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS49 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS49 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS50 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS50 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS50 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS50 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS51 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS51 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS51 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS51 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS52 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS52 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS52 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS52 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS53 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS53 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS53 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS53 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS54 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS54 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED
- BR54_TS54 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS54 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS103 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS103 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS103 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS103 : TEMPLATE_NOT_FOR_SCENARIO: 6 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS104 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS104 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS104 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS104 : TEMPLATE_NOT_FOR_SCENARIO: 6 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS105 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS105 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS105 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS105 : TEMPLATE_NOT_FOR_SCENARIO: 6 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS106 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS106 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS106 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS106 : TEMPLATE_NOT_FOR_SCENARIO: 6 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS107 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS107 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS107 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS107 : TEMPLATE_NOT_FOR_SCENARIO: 6 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS108 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS108 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS108 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS108 : TEMPLATE_NOT_FOR_SCENARIO: 6 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS109 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS109 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS109 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS109 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS110 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS110 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS110 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS110 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS111 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS111 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS111 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS111 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS112 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS112 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS112 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS112 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS113 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS113 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS113 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS113 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS114 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS114 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS114 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS114 : TEMPLATE_NOT_FOR_SCENARIO: 12 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS115 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS115 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS115 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS115 : TEMPLATE_NOT_FOR_SCENARIO: 13 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS116 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS116 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS116 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS116 : TEMPLATE_NOT_FOR_SCENARIO: 13 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS117 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS117 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS117 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS117 : TEMPLATE_NOT_FOR_SCENARIO: 13 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS118 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS118 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS118 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS118 : TEMPLATE_NOT_FOR_SCENARIO: 13 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS119 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS119 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS119 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS119 : TEMPLATE_NOT_FOR_SCENARIO: 13 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS120 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS120 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED
- BR54_TS120 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS120 : TEMPLATE_NOT_FOR_SCENARIO: 13 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS121 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR54_TS121 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR54_TS121 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS121 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS122 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR54_TS122 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR54_TS122 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS122 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS123 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR54_TS123 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR54_TS123 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS123 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS124 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR54_TS124 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR54_TS124 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS124 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS125 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR54_TS125 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR54_TS125 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS125 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS126 G-VF-08cf228c6b: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR54_TS126 G-VF-79c0bbb5c4: STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542
- BR54_TS126 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR54_TS126 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR54_TS55 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS56 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS57 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS58 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS59 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS60 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS61 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS62 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS63 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS64 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS65 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS66 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS67 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS68 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS69 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS70 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS71 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS72 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS73 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS74 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS75 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS76 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS77 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS78 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS79 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS80 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS81 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS82 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS83 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS84 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS85 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS86 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS87 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS88 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS89 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS90 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS91 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS92 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS93 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS94 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS95 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS96 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS97 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS98 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS99 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS100 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS101 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS102 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS127 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS128 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS129 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS130 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS131 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS132 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS133 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS134 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS135 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS136 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS137 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS138 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS139 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS140 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS141 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS142 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS143 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS144 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS145 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS146 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS147 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS148 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS149 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS150 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS151 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS152 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS153 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS154 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS155 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS156 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS157 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS158 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS159 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS160 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS161 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS162 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS163 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS164 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS165 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS166 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS167 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS168 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS169 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS170 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS171 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS172 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS173 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR54_TS174 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

24 of 24 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (54)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not HOSPITALITY-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not SUPERMARKET-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not PETROLEUM-ATTENDED |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACT@MCC_5542 | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542 |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_CONTACTLESS@MCC_5542 | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542 |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-PURCHASE-MAGSTRIPE@MCC_5542 | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542 |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542 |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-PURCHASE-EMV_FALLBACK@MCC_5542 | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542 |
| scenario_without_test_cases | TS-ATL105-DEBIT-INTERLINK-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | STORY_OTHER_CONTEXT: the story runs in contexts ['GENERAL'], not MCC_5542 |

## Validation findings

- T3_entry_lifecycle: TC-015813 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-015814 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-015815 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-015816 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-015818 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-015818 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-015819 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-015819 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-015820 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-015821 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-015821 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-015821 step 4: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-015822 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-015823 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-015929 step 1: required Segment 123 not populated
- T3_entry_lifecycle: TC-015997 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-015998 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-015999 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-015999 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-016000 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-016000 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-016001 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-016002 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-016003 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-016005 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-016005 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-016006 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-016007 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-016009 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-016087 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-016088 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
