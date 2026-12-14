# Test cases - BR58 BUYPASS ATL105 Bank of America/Deluxe EBT

Build `full-atl105-4bc1518c99`; mapping status **candidate**; merchants: **placeholder**; catalog `config/transaction_patterns.json` generated-2026-11-13.3.

Transaction-level test cases: each is a business transaction or flow run end to end. The spec's data-element rules are checked inside every step (rule checks); device rules are checkpoints. The test data is the request of each step; the expected response is on the test case, per step.

Naming: BR = `{Platform} {Spec} {Network} {Program}`; scenario = `{BR} {Transaction Category} – {Entry Mode}`; test case = `{BR} {Merchant} {Transaction Category} – {Entry Mode} {flow} → {outcome}`.

## Summary

| Measure | Value |
|---|---|
| Scenarios | 84 |
| Test cases | 148 |
| By status | pending_sme: 148 |
| By polarity | Positive: 137, Negative: 11 |
| Verification | PASS: 148 |
| Verification level | PASS: 135, PASS_WITH_ADVISORIES: 13 (PASS_WITH_ADVISORIES = no rule violated, but some constraints are not verifiable by the producer) |
| Response code tiers | FLAG: 122, ASSERT: 18, INFER: 8 |
| Scenarios with test cases | 12 / 84 |
| Validation | 15 finding(s) |

## By type

| Type | Test cases |
|---|---|
| happy_path Happy path | 49 |
| decision_table Decision table | 21 |
| valid_flow Valid flow | 24 |
| fault_recovery Fault / recovery | 8 |
| idempotency_retry Idempotency / duplicate / retry | 4 |
| running_total Running total / state | 24 |
| response_check Response / oracle check | 17 |
| single_rule_broken Single rule broken | 1 |

## BR58 BUYPASS ATL105 Bank of America/Deluxe EBT


### BR58_TS1 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR58_TS1_TC1 | TC-016784 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR58_TS1_TC2 | TC-016785 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] | happy_path | 0 | 1: 0 (FLAG) | pending_sme |
| BR58_TS1_TC3 | TC-016787 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Currency Code Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR58_TS1_TC4 | TC-016788 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR58_TS1_TC5 | TC-016789 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Customer Name → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR58_TS1_TC6 | TC-016791 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR58_TS1_TC7 | TC-016792 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Cardholder Language → approved | happy_path | 0 | 1: 0 (ASSERT) | pending_sme |
| BR58_TS1_TC8 | TC-016796 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (US / Canada terminal with the table sent (not validated)) → approved (to confirm) | decision_table | 0 | 1: 0 (FLAG) | pending_sme |
| BR58_TS1_TC9 | TC-016797 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) | decision_table | 0 | 1: 4 (FLAG) | pending_sme |
| BR58_TS1_TC10 | TC-016798 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR58_TS1_TC11 | TC-016799 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with cvm = online_pin → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR58_TS1_TC12 | TC-016800 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR58_TS1_TC13 | TC-016802 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 with the table sent) → approved | decision_table | 0 | 1: 0 (ASSERT) | pending_sme |
| BR58_TS1_TC14 | TC-016803 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (terminal state code 00 without the table) → declined (to confirm) | decision_table | 0 | 1: 1 (FLAG) | pending_sme |
| BR58_TS1_TC15 | TC-016804 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved | valid_flow | 0 -> 8 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR58_TS1_TC16 | TC-016805 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved | valid_flow | 0 -> Z | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR58_TS1_TC17 | TC-016806 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) | valid_flow | 0 -> 8 | 1: F (ASSERT) ; 2: 0 (FLAG) | pending_sme |
| BR58_TS1_TC18 | TC-016807 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved | valid_flow | 0 -> Z | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR58_TS1_TC19 | TC-016808 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved | valid_flow | 0 -> 0 | 1: F (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR58_TS1_TC20 | TC-016809 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: 0 (ASSERT) ; 3: 0 (ASSERT) | pending_sme |
| BR58_TS1_TC21 | TC-016810 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved | fault_recovery | 0 -> Z | 1: no response expected ; 2: 0 (ASSERT) | pending_sme |
| BR58_TS1_TC22 | TC-016811 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides | idempotency_retry | 0 -> Z -> Z -> Z | 1: 0 (ASSERT) ; 2: no response expected ; 3: no response expected ; 4: approved_or_unmatched (any of ) (ASSERT) | pending_sme |
| BR58_TS1_TC23 | TC-016812 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 8 -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR58_TS1_TC24 | TC-016813 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> Z -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR58_TS1_TC25 | TC-016814 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved | running_total | 0 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR58_TS1_TC26 | TC-016817 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR58_TS1_TC27 | TC-016819 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved | response_check | 0 | 1: 0 (ASSERT) | pending_sme |
| BR58_TS1_TC28 | TC-016820 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME | happy_path | 6 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS1_TC29 | TC-016821 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME | happy_path | 3 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS1_TC30 | TC-016822 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Mail/Phone Authorization Only (support to confirm) → outcome awaits SME | happy_path | B | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS1_TC31 | TC-016823 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Cancellation (support to confirm) → outcome awaits SME | happy_path | S | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS1_TC32 | TC-016824 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME | happy_path | A | 1: not stated by the spec (FLAG) | pending_sme |

### BR58_TS2 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR58_TS2_TC1 | TC-016825 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS2_TC2 | TC-016826 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS2_TC3 | TC-016828 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS2_TC4 | TC-016829 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS2_TC5 | TC-016830 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS2_TC6 | TC-016832 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS2_TC7 | TC-016833 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS2_TC8 | TC-016837 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS2_TC9 | TC-016838 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS2_TC10 | TC-016839 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS2_TC11 | TC-016840 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS2_TC12 | TC-016842 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS2_TC13 | TC-016843 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS2_TC14 | TC-016844 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS2_TC15 | TC-016845 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS2_TC16 | TC-016846 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS2_TC17 | TC-016847 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR58_TS2_TC18 | TC-016848 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS2_TC19 | TC-016849 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR58_TS2_TC20 | TC-016850 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR58_TS2_TC21 | TC-016851 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR58_TS2_TC22 | TC-016852 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS2_TC23 | TC-016854 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS2_TC24 | TC-016855 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS2_TC25 | TC-016857 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR58_TS3 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR58_TS3_TC1 | TC-016858 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS3_TC2 | TC-016859 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS3_TC3 | TC-016861 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS3_TC4 | TC-016862 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS3_TC5 | TC-016863 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS3_TC6 | TC-016865 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS3_TC7 | TC-016866 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS3_TC8 | TC-016870 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS3_TC9 | TC-016871 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS3_TC10 | TC-016872 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS3_TC11 | TC-016873 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with optional EBT Data Segment → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS3_TC12 | TC-016875 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with track = 1 → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS3_TC13 | TC-016876 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS3_TC14 | TC-016877 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS3_TC15 | TC-016878 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS3_TC16 | TC-016879 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS3_TC17 | TC-016880 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS3_TC18 | TC-016881 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR58_TS3_TC19 | TC-016882 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS3_TC20 | TC-016883 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR58_TS3_TC21 | TC-016884 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR58_TS3_TC22 | TC-016885 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR58_TS3_TC23 | TC-016886 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS3_TC24 | TC-016888 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS3_TC25 | TC-016889 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS3_TC26 | TC-016891 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR58_TS4 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR58_TS4_TC1 | TC-016892 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS4_TC2 | TC-016893 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved (to confirm) [Card Type 074] (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS4_TC3 | TC-016895 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Currency Code Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS4_TC4 | TC-016896 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Card Acceptor Terminal Identifier Information → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS4_TC5 | TC-016897 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Customer Name → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS4_TC6 | TC-016899 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Fraud Enhanced Data → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS4_TC7 | TC-016900 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Cardholder Language → approved (support to confirm) | happy_path | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS4_TC8 | TC-016904 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with avs = true → approved (to confirm) (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS4_TC9 | TC-016905 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = offline_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS4_TC10 | TC-016906 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with cvm = online_pin → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS4_TC11 | TC-016907 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with optional EBT Data Segment → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS4_TC12 | TC-016909 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm) | decision_table | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS4_TC13 | TC-016910 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal → approved (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS4_TC14 | TC-016911 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS4_TC15 | TC-016912 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm) (support to confirm) | valid_flow | 0 -> 8 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS4_TC16 | TC-016913 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal (partially approved, then Time-out Reversal for the approved amount) → approved (support to confirm) | valid_flow | 0 -> Z | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS4_TC17 | TC-016914 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase/Capture (first card partly approved, balance on a second card) → approved (support to confirm) | valid_flow | 0 -> 0 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS4_TC18 | TC-016915 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal, then Purchase/Capture (authored flow FLOW-TIMEOUT-NEXT-TRANSACTION) → approved (support to confirm) | fault_recovery | 0 -> Z -> 0 | 1: no response expected ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR58_TS4_TC19 | TC-016916 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (no response), then Time-out Reversal → approved (support to confirm) | fault_recovery | 0 -> Z | 1: no response expected ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS4_TC20 | TC-016917 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal x3 resent (authored flow FLOW-TOR-RETRY) → issuer_decides (support to confirm) | idempotency_retry | 0 -> Z -> Z -> Z | 1: not stated by the spec (FLAG) ; 2: no response expected ; 3: no response expected ; 4: not stated by the spec (FLAG) | pending_sme |
| BR58_TS4_TC21 | TC-016918 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 8 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR58_TS4_TC22 | TC-016919 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Time-out Reversal, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> Z -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR58_TS4_TC23 | TC-016920 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 0 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS4_TC24 | TC-016922 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS4_TC25 | TC-016923 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with Universal Unique Identifier, response table checked → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS4_TC26 | TC-016925 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with CVV Information (match), result returned → approved (support to confirm) | response_check | 0 | 1: not stated by the spec (FLAG) | pending_sme |

### BR58_TS5 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR58_TS5_TC1 | TC-016926 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR58_TS5_TC2 | TC-016927 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] | happy_path | 7 | 1: 0 (FLAG) | pending_sme |
| BR58_TS5_TC3 | TC-016928 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved | valid_flow | 7 -> U | 1: 0 (ASSERT) ; 2: 0 (ASSERT) | pending_sme |
| BR58_TS5_TC4 | TC-016929 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> U -> 990 | 1: 0 (ASSERT) ; 2: 0 (ASSERT) ; 3: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |
| BR58_TS5_TC5 | TC-016930 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved | running_total | 7 -> 990 | 1: 0 (FLAG) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR58_TS6 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR58_TS6_TC1 | TC-016932 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS6_TC2 | TC-016933 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS6_TC3 | TC-016934 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS6_TC4 | TC-016935 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR58_TS6_TC5 | TC-016936 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS6_TC6 | TC-016937 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR58_TS7 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR58_TS7_TC1 | TC-016938 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS7_TC2 | TC-016939 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS7_TC3 | TC-016940 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS7_TC4 | TC-016941 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR58_TS7_TC5 | TC-016942 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS7_TC6 | TC-016943 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR58_TS8 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR58_TS8_TC1 | TC-016966 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return Nonfuel Amount one byte over its documented maximum length (7) → declined (support to confirm) | single_rule_broken | Financial Transaction Request | not stated by the spec (FLAG) | pending_sme |
| BR58_TS8_TC2 | TC-016944 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS8_TC3 | TC-016945 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return → approved (to confirm) [Card Type 074] (support to confirm) | happy_path | 7 | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS8_TC4 | TC-016946 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return → approved (support to confirm) | valid_flow | 7 -> U | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS8_TC5 | TC-016947 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Void of a Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> U -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) ; 3: not stated by the spec (FLAG) | pending_sme |
| BR58_TS8_TC6 | TC-016948 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | 7 -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS8_TC7 | TC-016949 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Merchandise Return (card issuer declines) → declined (to confirm) (support to confirm) | response_check | 7 | 1: not stated by the spec (FLAG) | pending_sme |

### BR58_TS9 BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR58_TS9_TC1 | TC-016950 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR58_TS9_TC2 | TC-016951 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry → approved [Card Type 074] | happy_path | E | 1: approved (any of 0) (INFER) | pending_sme |
| BR58_TS9_TC3 | TC-016952 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved | running_total | E -> 990 | 1: approved (any of 0) (INFER) ; 2: approved (any of 5, 6, B, D, N, W) (INFER) | pending_sme |

### BR58_TS10 BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Magnetic Stripe (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR58_TS10_TC1 | TC-016954 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS10_TC2 | TC-016955 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry → approved [Card Type 074] (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS10_TC3 | TC-016956 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS10_TC4 | TC-016957 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Magnetic Stripe Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR58_TS11 BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Manual / Keyed (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR58_TS11_TC1 | TC-016958 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS11_TC2 | TC-016959 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry → approved [Card Type 074] (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS11_TC3 | TC-016960 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS11_TC4 | TC-016961 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Manual / Keyed Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

### BR58_TS12 BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Mobile Commerce Device (unconfirmed)

| TC | ID | Test case | Type | Steps (Transaction Type) | Expected response | Status |
|---|---|---|---|---|---|---|
| BR58_TS12_TC1 | TC-016962 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS12_TC2 | TC-016963 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry → approved [Card Type 074] (support to confirm) | happy_path | E | 1: not stated by the spec (FLAG) | pending_sme |
| BR58_TS12_TC3 | TC-016964 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry, then Totals Request (totals before/after the flow) → approved (support to confirm) | running_total | E -> 990 | 1: not stated by the spec (FLAG) ; 2: not stated by the spec (FLAG) | pending_sme |
| BR58_TS12_TC4 | TC-016965 | BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS Contactless Mobile Commerce Device Balance Inquiry (card issuer declines) → declined (support to confirm) | response_check | E | 1: not stated by the spec (FLAG) | pending_sme |

## Scenarios without test cases

- BR58_TS13 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe
- BR58_TS14 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe
- BR58_TS15 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed
- BR58_TS16 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR58_TS17 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe
- BR58_TS18 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe
- BR58_TS19 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed
- BR58_TS20 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR58_TS21 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Magnetic Stripe
- BR58_TS22 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Magnetic Stripe
- BR58_TS23 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Manual / Keyed
- BR58_TS24 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device
- BR58_TS25 BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Magnetic Stripe
- BR58_TS26 BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Magnetic Stripe
- BR58_TS27 BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Manual / Keyed
- BR58_TS28 BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Mobile Commerce Device
- BR58_TS29 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe
- BR58_TS30 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe
- BR58_TS31 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed
- BR58_TS32 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR58_TS33 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Magnetic Stripe
- BR58_TS34 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Magnetic Stripe
- BR58_TS35 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Manual / Keyed
- BR58_TS36 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device
- BR58_TS37 BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Magnetic Stripe
- BR58_TS38 BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Magnetic Stripe
- BR58_TS39 BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Manual / Keyed
- BR58_TS40 BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Mobile Commerce Device
- BR58_TS41 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe
- BR58_TS42 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe
- BR58_TS43 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed
- BR58_TS44 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR58_TS45 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Magnetic Stripe
- BR58_TS46 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Magnetic Stripe
- BR58_TS47 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Manual / Keyed
- BR58_TS48 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device
- BR58_TS49 BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Magnetic Stripe
- BR58_TS50 BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Magnetic Stripe
- BR58_TS51 BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Manual / Keyed
- BR58_TS52 BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Mobile Commerce Device
- BR58_TS53 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe
- BR58_TS54 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe
- BR58_TS55 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed
- BR58_TS56 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR58_TS57 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Magnetic Stripe
- BR58_TS58 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Magnetic Stripe
- BR58_TS59 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Manual / Keyed
- BR58_TS60 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device
- BR58_TS61 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe
- BR58_TS62 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe
- BR58_TS63 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed
- BR58_TS64 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR58_TS65 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Magnetic Stripe
- BR58_TS66 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Magnetic Stripe
- BR58_TS67 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Manual / Keyed
- BR58_TS68 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device
- BR58_TS69 BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Magnetic Stripe
- BR58_TS70 BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Magnetic Stripe
- BR58_TS71 BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Manual / Keyed
- BR58_TS72 BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Mobile Commerce Device
- BR58_TS73 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Magnetic Stripe
- BR58_TS74 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe
- BR58_TS75 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Manual / Keyed
- BR58_TS76 BUYPASS ATL105 Bank of America/Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device
- BR58_TS77 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Magnetic Stripe
- BR58_TS78 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Magnetic Stripe
- BR58_TS79 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Manual / Keyed
- BR58_TS80 BUYPASS ATL105 Bank of America/Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device
- BR58_TS81 BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Magnetic Stripe
- BR58_TS82 BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Magnetic Stripe
- BR58_TS83 BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Manual / Keyed
- BR58_TS84 BUYPASS ATL105 Bank of America/Deluxe EBT Balance Inquiry – Contactless Mobile Commerce Device

## Planned but not generated

- BR58_TS1 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS1 : TEMPLATE_NOT_FOR_SCENARIO: 22 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS2 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS2 : TEMPLATE_NOT_FOR_SCENARIO: 31 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS3 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS3 : TEMPLATE_NOT_FOR_SCENARIO: 31 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS4 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS4 : TEMPLATE_NOT_FOR_SCENARIO: 32 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS5 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS5 : TEMPLATE_NOT_FOR_SCENARIO: 93 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS6 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS6 : TEMPLATE_NOT_FOR_SCENARIO: 93 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS7 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS7 : TEMPLATE_NOT_FOR_SCENARIO: 93 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS8 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS8 : TEMPLATE_NOT_FOR_SCENARIO: 93 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS9 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS9 : TEMPLATE_NOT_FOR_SCENARIO: 96 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS10 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS10 : TEMPLATE_NOT_FOR_SCENARIO: 96 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS11 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS11 : TEMPLATE_NOT_FOR_SCENARIO: 96 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS12 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS12 : TEMPLATE_NOT_FOR_SCENARIO: 96 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS13 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS13 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS14 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS14 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS15 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS15 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS16 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS16 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS17 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS17 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS18 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS18 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS19 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS19 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS20 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS20 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS21 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS21 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS22 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS22 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS23 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS23 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS24 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS24 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS25 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS25 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS26 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS26 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS27 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS27 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS28 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS28 : TEMPLATE_NOT_FOR_SCENARIO: 5 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS53 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS53 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS54 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS54 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS55 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS55 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS56 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS56 : TEMPLATE_NOT_FOR_SCENARIO: 3 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS57 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS57 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS58 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS58 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS59 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS59 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS60 G-VF-2f96fad5f5: STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK)
- BR58_TS60 : TEMPLATE_NOT_FOR_SCENARIO: 10 template(s) apply to another transaction category or entry mode (or run on the category's representative entry mode)
- BR58_TS29 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS30 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS31 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS32 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS33 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS34 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS35 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS36 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS37 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS38 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS39 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS40 : deferred_pending_sme: context MAIL_ORDER-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS41 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS42 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS43 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS44 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS45 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS46 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS47 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS48 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS49 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS50 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS51 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS52 : deferred_pending_sme: context UTILITIES-ATTENDED waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS61 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS62 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS63 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS64 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS65 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS66 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS67 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS68 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS69 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS70 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS71 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS72 : deferred_pending_sme: context MCC_6051 waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS73 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS74 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS75 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS76 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS77 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS78 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS79 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS80 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS81 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS82 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS83 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)
- BR58_TS84 : deferred_pending_sme: context MCC_6211 waits for an SME decision (scenario listed, test cases deferred)

## Follow-on legs (reversal / void / cancellation ...)

12 of 12 follow-on leg combination(s) run inside a flow test case; 0 not exercised, 0 blocked.

## Coverage gaps (24)

| Kind | Scenario / leg / template | Reason |
|---|---|---|
| scenario_without_test_cases | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-MANUAL@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |
| scenario_without_test_cases | TS-ATL105-EBT-BANK_OF_AMERICA_DELUXE-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | STORY_OTHER_BR_KIND: the story is a OPERATIONS template, planned by that BR kind (this plan covers NETWORK) |

## Validation findings

- T3_entry_lifecycle: TC-016804 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-016805 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-016806 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-016807 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-016809 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-016809 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-016810 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-016811 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-016811 step 3: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-016811 step 4: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-016812 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-016813 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T4_required_segment: TC-016909 step 1: required Segment 123 not populated
- T3_entry_lifecycle: TC-016928 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
- T3_entry_lifecycle: TC-016929 step 2: follow-on entry 90 after original 90 (expected 02, p.638)
