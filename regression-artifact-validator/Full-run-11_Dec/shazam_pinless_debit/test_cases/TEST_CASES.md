# Test cases - BR65 BUYPASS ATL105 Shazam PINless POS Debit

Build `full-atl105-f9836370e0`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 75 |
| Test cases | 172 |
| By status | pending_sme: 172 |
| By polarity | Positive: 158, Negative: 14 |
| Verification | PASS: 172 |
| Verification level | PASS_WITH_ADVISORIES: 171, PASS: 1 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 91, ASSERT: 72, INFER: 9 |
| Scenarios with test cases | 10 / 75 |
| Validation | 10 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 52 |
| alternate_path Alternate path | 15 |
| decision_table Decision table | 21 |
| valid_flow Valid flow | 15 |
| fault_recovery Fault / recovery | 10 |
| idempotency_retry Idempotency / duplicate / retry | 5 |
| running_total Running total / state | 15 |
| pairwise Interaction (pairwise) | 7 |
| response_check Response / oracle check | 24 |
| single_rule_broken Single rule broken | 8 |

## BR65 BUYPASS ATL105 Shazam PINless POS Debit


### BR65_TS1 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR65_TS1_TC1 | TC-018925 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Terminal Identifier one byte over its documented maximum length (22) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR65_TS1_TC2 | TC-018928 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture Approval Number contains a character outside its character type (AN) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR65_TS1_TC3 | TC-018927 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined | single_rule_broken | EMV Financial Transaction Request | 1 (FLAG) | pending_sme |
| BR65_TS1_TC4 | TC-018752 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR65_TS1_TC5 | TC-018753 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS1_TC6 | TC-018754 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS1_TC7 | TC-018755 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS1_TC8 | TC-018756 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS1_TC9 | TC-018757 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS1_TC10 | TC-018758 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS1_TC11 | TC-018759 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS1_TC12 | TC-018760 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Clerk ID → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS1_TC13 | TC-018761 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS1_TC14 | TC-018762 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS1_TC15 | TC-018763 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR65_TS1_TC16 | TC-018764 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS1_TC17 | TC-018765 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS1_TC18 | TC-018766 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (final-amount transaction with the table sent) → issuer_decides | decision_table | 0 | 1: issuer_decides (any of 0, 1, 2) (FLAG) | pending_sme |
| BR65_TS1_TC19 | TC-018767 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS1_TC20 | TC-018768 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR65_TS1_TC21 | TC-018769 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR65_TS1_TC22 | TC-018770 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR65_TS1_TC23 | TC-018771 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR65_TS1_TC24 | TC-018772 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR65_TS1_TC25 | TC-018773 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR65_TS1_TC26 | TC-018774 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR65_TS1_TC27 | TC-018775 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR65_TS1_TC28 | TC-018776 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with online pin → approved (to confirm) | pairwise | 0 | 1: 0 (FLAG) | pending_sme |
| BR65_TS1_TC29 | TC-018777 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture (EMV Response Data Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS1_TC30 | TC-018779 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS1_TC31 | TC-018780 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 0 | 1: 4 (ASSERT) | pending_sme |
| BR65_TS1_TC32 | TC-018781 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR65_TS2 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR65_TS2_TC1 | TC-018929 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Local Date and Local Time one byte over its documented maximum length (10) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR65_TS2_TC2 | TC-018924 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture Required field Terminal Identifier sent empty → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR65_TS2_TC3 | TC-018782 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR65_TS2_TC4 | TC-018783 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Entry Mode Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS2_TC5 | TC-018784 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS2_TC6 | TC-018785 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS2_TC7 | TC-018786 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS2_TC8 | TC-018787 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Point-of-Service Terminal Capability Codes → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS2_TC9 | TC-018788 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS2_TC10 | TC-018789 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS2_TC11 | TC-018790 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Clerk ID → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS2_TC12 | TC-018791 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Sub Table ID "18" → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS2_TC13 | TC-018792 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS2_TC14 | TC-018793 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR65_TS2_TC15 | TC-018794 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS2_TC16 | TC-018795 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS2_TC17 | TC-018796 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS2_TC18 | TC-018797 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR65_TS2_TC19 | TC-018798 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR65_TS2_TC20 | TC-018799 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR65_TS2_TC21 | TC-018800 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR65_TS2_TC22 | TC-018801 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR65_TS2_TC23 | TC-018802 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR65_TS2_TC24 | TC-018803 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR65_TS2_TC25 | TC-018804 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR65_TS2_TC26 | TC-018805 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture on a POS terminal with online pin → approved (to confirm) | pairwise | 0 | 1: 0 (FLAG) | pending_sme |
| BR65_TS2_TC27 | TC-018806 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture (EMV Response Data Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS2_TC28 | TC-018808 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS2_TC29 | TC-018809 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 0 | 1: 4 (ASSERT) | pending_sme |
| BR65_TS2_TC30 | TC-018810 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |

### BR65_TS3 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR65_TS3_TC1 | TC-018811 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR65_TS3_TC2 | TC-018812 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS3_TC3 | TC-018813 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS3_TC4 | TC-018814 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS3_TC5 | TC-018815 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS3_TC6 | TC-018816 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Point-of-Service Terminal Capability Codes → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS3_TC7 | TC-018817 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS3_TC8 | TC-018818 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS3_TC9 | TC-018819 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Clerk ID → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS3_TC10 | TC-018820 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Sub Table ID "18" → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS3_TC11 | TC-018821 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved | alternate_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS3_TC12 | TC-018822 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR65_TS3_TC13 | TC-018823 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR65_TS3_TC14 | TC-018824 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS3_TC15 | TC-018825 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS3_TC16 | TC-018826 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS3_TC17 | TC-018827 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | pending_sme |
| BR65_TS3_TC18 | TC-018828 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR65_TS3_TC19 | TC-018829 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR65_TS3_TC20 | TC-018830 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR65_TS3_TC21 | TC-018831 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR65_TS3_TC22 | TC-018832 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR65_TS3_TC23 | TC-018833 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR65_TS3_TC24 | TC-018834 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR65_TS3_TC25 | TC-018835 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR65_TS3_TC26 | TC-018836 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture on a POS terminal with online pin → approved (to confirm) | pairwise | 0 | 1: 0 (FLAG) | pending_sme |
| BR65_TS3_TC27 | TC-018837 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture (Additional Information Data Segment returned) → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS3_TC28 | TC-018839 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS3_TC29 | TC-018840 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved | response_check | 0 | 1: 4 (ASSERT) | pending_sme |
| BR65_TS3_TC30 | TC-018841 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR65_TS3_TC31 | TC-018842 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS3_TC32 | TC-018843 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS3_TC33 | TC-018844 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS3_TC34 | TC-018845 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME | happy_path | 8 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS3_TC35 | TC-018846 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME | happy_path | S | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS3_TC36 | TC-018847 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Balance Inquiry (support to confirm) → outcome awaits SME | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS3_TC37 | TC-018848 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR65_TS4 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR65_TS4_TC1 | TC-018849 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC2 | TC-018850 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Entry Mode Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC3 | TC-018851 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC4 | TC-018852 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC5 | TC-018853 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC6 | TC-018854 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Point-of-Service Terminal Capability Codes → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC7 | TC-018855 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC8 | TC-018856 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC9 | TC-018857 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Clerk ID → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC10 | TC-018858 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Sub Table ID "18" → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC11 | TC-018859 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC12 | TC-018860 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC13 | TC-018861 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC14 | TC-018862 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC15 | TC-018863 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC16 | TC-018864 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC17 | TC-018865 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC18 | TC-018866 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC19 | TC-018867 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC20 | TC-018868 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC21 | TC-018869 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC22 | TC-018870 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC23 | TC-018871 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture on a POS terminal with online pin → approved (to confirm) (support to confirm) | pairwise | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC24 | TC-018872 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (Additional Information Data Segment returned) → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC25 | TC-018873 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC26 | TC-018874 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC27 | TC-018875 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS4_TC28 | TC-018876 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR65_TS5 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR65_TS5_TC1 | TC-018877 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC2 | TC-018878 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Point-of-Service Entry Mode Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC3 | TC-018879 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC4 | TC-018880 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC5 | TC-018881 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC6 | TC-018882 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Point-of-Service Terminal Capability Codes → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC7 | TC-018883 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC8 | TC-018884 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC9 | TC-018885 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture via the alternate path for Clerk ID → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC10 | TC-018886 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture via the alternate path for Sub Table ID "18" → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC11 | TC-018887 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture via the alternate path for Moneris Day End Bath Close Segment Format (Request) → approved (support to confirm) | alternate_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC12 | TC-018888 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC13 | TC-018889 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC14 | TC-018890 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC15 | TC-018891 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC16 | TC-018892 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC17 | TC-018893 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC18 | TC-018894 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC19 | TC-018895 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC20 | TC-018896 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC21 | TC-018897 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC22 | TC-018898 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC23 | TC-018899 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture on a POS terminal with online pin → approved (to confirm) (support to confirm) | pairwise | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC24 | TC-018900 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (Additional Information Data Segment returned) → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC25 | TC-018901 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC26 | TC-018902 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC27 | TC-018903 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS5_TC28 | TC-018904 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR65_TS6 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR65_TS6_TC1 | TC-018905 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR65_TS6_TC2 | TC-018906 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR65_TS6_TC3 | TC-018907 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm) | pairwise | 7 | 1: 0 (FLAG) | pending_sme |

### BR65_TS7 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR65_TS7_TC1 | TC-018926 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Required field Terminal Identifier omitted → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR65_TS7_TC2 | TC-018923 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined | single_rule_broken | EMV Financial Transaction Request | 1 (ASSERT) | pending_sme |
| BR65_TS7_TC3 | TC-018909 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR65_TS7_TC4 | TC-018910 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR65_TS7_TC5 | TC-018911 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contactless Chip Merchandise Return on a POS terminal with offline pin → approved (to confirm) | pairwise | 7 | 1: 0 (FLAG) | pending_sme |

### BR65_TS8 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR65_TS8_TC1 | TC-018913 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR65_TS8_TC2 | TC-018914 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR65_TS8_TC3 | TC-018916 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return (not supported for this card) → declined (to confirm) | single_rule_broken | 7 -> U | 1: 0 (ASSERT) ; 2: 1 (FLAG) | pending_sme |

### BR65_TS9 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR65_TS9_TC1 | TC-018917 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS9_TC2 | TC-018918 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR65_TS9_TC3 | TC-018919 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR65_TS10 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR65_TS10_TC1 | TC-018920 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR65_TS10_TC2 | TC-018921 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR65_TS10_TC3 | TC-018922 | BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS Chip Fallback Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

## Scenarios without test cases

- BR65_TS11 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip
- BR65_TS12 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip
- BR65_TS13 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR65_TS14 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR65_TS15 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback
- BR65_TS16 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip
- BR65_TS17 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip
- BR65_TS18 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR65_TS19 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR65_TS20 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback
- BR65_TS21 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip
- BR65_TS22 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip
- BR65_TS23 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe
- BR65_TS24 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR65_TS25 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback
- BR65_TS26 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip
- BR65_TS27 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip
- BR65_TS28 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR65_TS29 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR65_TS30 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback
- BR65_TS31 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip
- BR65_TS32 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip
- BR65_TS33 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe
- BR65_TS34 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR65_TS35 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback
- BR65_TS36 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip
- BR65_TS37 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip
- BR65_TS38 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR65_TS39 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR65_TS40 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback
- BR65_TS41 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip
- BR65_TS42 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip
- BR65_TS43 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe
- BR65_TS44 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR65_TS45 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback
- BR65_TS46 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip
- BR65_TS47 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip
- BR65_TS48 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR65_TS49 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR65_TS50 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback
- BR65_TS51 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip
- BR65_TS52 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip
- BR65_TS53 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe
- BR65_TS54 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR65_TS55 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback
- BR65_TS56 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip
- BR65_TS57 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip
- BR65_TS58 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR65_TS59 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR65_TS60 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback
- BR65_TS61 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip
- BR65_TS62 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip
- BR65_TS63 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe
- BR65_TS64 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR65_TS65 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback
- BR65_TS66 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip
- BR65_TS67 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip
- BR65_TS68 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe
- BR65_TS69 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe
- BR65_TS70 BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback
- BR65_TS71 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip
- BR65_TS72 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip
- BR65_TS73 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe
- BR65_TS74 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe
- BR65_TS75 BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback

## Planned but not generated

- BR65_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 24 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 25 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 16 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 28 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 28 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 83 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 83 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 83 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 84 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 84 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS23 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS23 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS24 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS24 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS25 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS25 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS46 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS46 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS47 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS47 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS48 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS48 : TEMPLATE_NOT_FOR_SCENARIO: 2 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS49 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS49 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS50 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS50 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS51 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS51 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS52 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS52 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS53 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS53 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS54 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS54 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS55 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR65_TS55 : TEMPLATE_NOT_FOR_SCENARIO: 8 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR65_TS26 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS27 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS28 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS29 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS30 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS31 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS32 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS33 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS34 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS35 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS36 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS37 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS38 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS39 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS40 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS41 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS42 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS43 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS44 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS45 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS56 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS57 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS58 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS59 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS60 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS61 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS62 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS63 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS64 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS65 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS66 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS67 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS68 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS69 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS70 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS71 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS72 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS73 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS74 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR65_TS75 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

5 of 5 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (25)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-SHAZAM-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-PINLESS_DEBIT-SHAZAM-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |

## Validation findings

- T3_entry_lifecycle: TC-018828 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-018829 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-018831 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-018831 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-018832 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-018833 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-018833 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-018833 step 4: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-018834 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-018916 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
